"""Local stand-in server for the Module 3-9 recordings (Module 9: /health, HOST env for containers) (Module 6 adds tool calling).
Module 7: LOCAL_MODEL and PORT env vars let a second copy run a bigger local judge model
(Qwen2.5-1.5B-Instruct on port 8801) next to the 0.5B generator on port 8800.

No paid API key is used in this course recording. This small FastAPI app runs a tiny
open-weights model (Qwen2.5-0.5B-Instruct, Apache-2.0) on the CPU and answers in the
request/response *format* of three provider APIs, so the official SDKs can talk to it:
  POST /v1/responses      (OpenAI Responses API shape, incl. streaming)
  POST /v1/messages       (Anthropic Messages API shape)
  POST /v1/interactions   (Gemini Interactions API shape)
Structured outputs: when a /v1/responses request carries text.format = json_schema, the
server does a simple form of constrained decoding (flat objects with enum and string
fields): it writes the JSON keys itself, lets the model pick only allowed enum values, and
stops strings at the closing quote. Real providers do this with a full grammar engine.
Tool calling (Module 6): when a /v1/responses request carries `tools` (function tools), the
tool schemas are passed to Qwen2.5's own chat template, which asks the model to reply with
<tool_call>{"name": ..., "arguments": {...}}</tool_call>. The server parses those tags into
Responses-API `function_call` output items, and turns `function_call` / `function_call_output`
input items back into the template's assistant tool calls and `tool` messages. If the model's
JSON is malformed, the server makes two small repairs (it adds missing closing braces and accepts
raw newlines inside strings); anything else comes back as plain text. Real providers use
constrained decoding, so their tool-call JSON is always valid.
tool_choice "required" (or a named function) is honoured by starting the reply with the
opening of a tool call, so the model can only choose which tool and which arguments.
It is NOT the real OpenAI, Anthropic or Gemini service, and it ignores the model name
for routing. Answers come from the local model with greedy decoding (repeatable).
"""
import json, os, re, threading, time, uuid
import torch
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer

MODEL_ID = os.environ.get("LOCAL_MODEL", "Qwen/Qwen2.5-0.5B-Instruct")
torch.manual_seed(0); torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "6")))
tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float32).eval()
LOCK = threading.Lock()
app = FastAPI()

def _text(c):
    if isinstance(c, list):
        return "".join(p.get("text", "") or p.get("output", "") for p in c if isinstance(p, dict))
    return c or ""

def to_messages(system, items):
    msgs = [{"role": "system", "content": system}] if system else []
    if isinstance(items, str):
        return msgs + [{"role": "user", "content": items}]
    for m in items:
        t = m.get("type", "message")
        if t == "function_call":
            try: args = json.loads(m.get("arguments") or "{}")
            except Exception: args = {"raw": m.get("arguments")}
            call = {"type": "function", "function": {"name": m["name"], "arguments": args}}
            if msgs and msgs[-1]["role"] == "assistant" and msgs[-1].get("tool_calls") is not None:
                msgs[-1]["tool_calls"].append(call)
            else:
                msgs.append({"role": "assistant", "content": "", "tool_calls": [call]})
        elif t == "function_call_output":
            out = m.get("output", "")
            msgs.append({"role": "tool", "content": out if isinstance(out, str) else _text(out)})
        elif t == "message" or "role" in m:
            role = m.get("role", "user"); role = "system" if role == "developer" else role
            msgs.append({"role": role, "content": _text(m.get("content", ""))})
    return msgs

def encode(msgs, tools=None):
    kw = {"tools": tools} if tools else {}
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True, **kw)
    return ids["input_ids"]

def generate(msgs, max_new, tools=None, prefix=""):
    ids = encode(msgs, tools)
    if prefix:                                   # tool_choice "required": the reply must start a tool call
        ids = torch.cat([ids, tok(prefix, add_special_tokens=False, return_tensors="pt")["input_ids"]], 1)
    with LOCK, torch.no_grad():
        out = model.generate(ids, attention_mask=torch.ones_like(ids), max_new_tokens=max_new, do_sample=False)
    new = out[0, ids.shape[1]:]
    stop = "max_tokens" if len(new) >= max_new and new[-1].item() != tok.eos_token_id else "end"
    text = prefix + tok.decode(new, skip_special_tokens=False).replace("<|im_end|>", "").replace("<|endoftext|>", "")
    return text.strip(), ids.shape[1], len(new), stop

def stream_tokens(msgs, max_new):
    ids = encode(msgs)
    st = TextIteratorStreamer(tok, skip_prompt=True, skip_special_tokens=True)
    def run():
        with LOCK, torch.no_grad():
            model.generate(ids, attention_mask=torch.ones_like(ids), max_new_tokens=max_new, do_sample=False, streamer=st)
    threading.Thread(target=run, daemon=True).start()
    return ids.shape[1], st

def _resolve(prop, defs):
    if "$ref" in prop: return defs[prop["$ref"].split("/")[-1]]
    return prop

def constrained_json(msgs, schema):
    """Greedy, schema-guided generation for flat objects of enum / string / boolean fields."""
    prompt = encode(msgs)[0].tolist()
    defs = schema.get("$defs", {}); text = "{"
    def ids_for(t): return prompt + tok(t, add_special_tokens=False)["input_ids"]
    with LOCK, torch.no_grad():
        for k, (name, prop) in enumerate(schema["properties"].items()):
            prop = _resolve(prop, defs)
            text += ("" if k == 0 else ", ") + json.dumps(name) + ": "
            options = prop.get("enum") or ([True, False] if prop.get("type") == "boolean" else None)
            if options:                      # score every allowed value, keep the most likely
                best, best_lp = None, -1e9
                for opt in options:
                    base = ids_for(text); full = ids_for(text + json.dumps(opt)); n = len(full) - len(base)
                    lp = torch.log_softmax(model(torch.tensor([full])).logits[0], -1)
                    score = sum(lp[len(full) - n - 1 + j, full[len(full) - n + j]].item() for j in range(n)) / n
                    if score > best_lp: best, best_lp = opt, score
                text += json.dumps(best)
            else:                            # free text string, stopped at the closing quote
                limit = prop.get("maxLength", 200); val = ""
                for _ in range(60):
                    nxt = model(torch.tensor([ids_for(text + '"' + val)])).logits[0, -1].argmax().item()
                    piece = tok.decode([nxt])
                    if '"' in piece or "\n" in piece or nxt == tok.eos_token_id:
                        val += piece.split('"')[0].split("\n")[0]; break
                    val += piece
                    if len(val) >= limit: break
                text += json.dumps(val[:limit].strip())
    return text + "}"

def rid(p): return f"{p}_{uuid.uuid4().hex[:16]}"

# ---------- OpenAI Responses shape ----------
def oa_response(model_name, text, n_in, n_out, status="completed"):
    return {"id": rid("resp"), "object": "response", "created_at": int(time.time()), "status": status,
            "model": model_name, "output": [{"type": "message", "id": rid("msg"), "status": "completed", "role": "assistant",
            "content": [{"type": "output_text", "text": text, "annotations": []}]}],
            "usage": {"input_tokens": n_in, "output_tokens": n_out, "total_tokens": n_in + n_out,
                      "input_tokens_details": {"cached_tokens": 0}, "output_tokens_details": {"reasoning_tokens": 0}}}

@app.post("/v1/responses")
async def responses(req: Request):
    b = await req.json()
    msgs = to_messages(b.get("instructions"), b.get("input", ""))
    max_new = int(b.get("max_output_tokens") or 200)
    fmt = (b.get("text") or {}).get("format") or {}
    if fmt.get("type") == "json_schema":
        text = constrained_json(msgs, fmt["schema"]); n_in = encode(msgs).shape[1]
        return JSONResponse(oa_response(b.get("model"), text, n_in, len(tok(text)["input_ids"])))
    tools = [{"type": "function", "function": {"name": t["name"], "description": t.get("description", ""),
              "parameters": t.get("parameters") or {"type": "object", "properties": {}}}}
             for t in (b.get("tools") or []) if t.get("type") == "function"]
    if b.get("tool_choice") == "none": tools = []
    if tools and not b.get("stream"):
        tc = b.get("tool_choice"); prefix = ""
        if tc == "required": prefix = '<tool_call>\n{"name": "'
        elif isinstance(tc, dict) and tc.get("name"): prefix = '<tool_call>\n{"name": "' + tc["name"] + '", "arguments": '
        text, n_in, n_out, _ = generate(msgs, max_new, tools, prefix)
        r = oa_response(b.get("model"), text, n_in, n_out)
        calls = []
        for blk in re.findall(r"<tool_call>(.*?)(?:</tool_call>|$)", text, re.S):
            blk = blk.strip(); blk += "}" * max(0, blk.count("{") - blk.count("}"))   # patch missing closing braces
            try:
                d = json.loads(blk, strict=False); calls.append((d["name"], d.get("arguments", {})))
            except Exception:
                calls = []; break
        if calls:
            r["output"] = [{"type": "function_call", "id": rid("fc"), "call_id": rid("call"), "name": n,
                            "arguments": json.dumps(a), "status": "completed"} for n, a in calls]
        return JSONResponse(r)
    if not b.get("stream"):
        text, n_in, n_out, _ = generate(msgs, max_new)
        return JSONResponse(oa_response(b.get("model"), text, n_in, n_out))
    n_in, st = stream_tokens(msgs, max_new)
    def sse():
        seq = 0; parts = []
        def ev(d):
            nonlocal seq; d["sequence_number"] = seq; seq += 1
            return f"event: {d['type']}\ndata: {json.dumps(d)}\n\n"
        base = oa_response(b.get("model"), "", n_in, 0, status="in_progress"); base["output"] = []
        yield ev({"type": "response.created", "response": base})
        for piece in st:
            if piece:
                parts.append(piece)
                yield ev({"type": "response.output_text.delta", "item_id": "msg_0", "output_index": 0, "content_index": 0, "delta": piece, "logprobs": []})
        text = "".join(parts).strip()
        yield ev({"type": "response.completed", "response": oa_response(b.get("model"), text, n_in, len(tok(text)["input_ids"]))})
    return StreamingResponse(sse(), media_type="text/event-stream")

# ---------- Anthropic Messages shape ----------
@app.post("/v1/messages")
async def messages(req: Request):
    b = await req.json()
    sys_ = b.get("system")
    if isinstance(sys_, list): sys_ = "".join(p.get("text", "") for p in sys_)
    text, n_in, n_out, stop = generate(to_messages(sys_, b["messages"]), int(b.get("max_tokens", 200)))
    return JSONResponse({"id": rid("msg"), "type": "message", "role": "assistant", "model": b.get("model"),
        "content": [{"type": "text", "text": text}], "stop_reason": "max_tokens" if stop == "max_tokens" else "end_turn",
        "stop_sequence": None, "usage": {"input_tokens": n_in, "output_tokens": n_out}})

# ---------- Gemini Interactions shape ----------
@app.post("/v1/interactions")
async def interactions(req: Request):
    b = await req.json()
    inp = b.get("input", "")
    if isinstance(inp, list):
        inp = "".join(p.get("text", "") for p in inp if isinstance(p, dict))
    sysi = b.get("system_instruction")
    gc = b.get("generation_config") or {}
    text, n_in, n_out, _ = generate(to_messages(sysi, inp), int(gc.get("max_output_tokens", 200)))
    return JSONResponse({"id": rid("int"), "status": "completed", "model": b.get("model"),
        "steps": [{"type": "model_output", "content": [{"type": "text", "text": text}]}],
        "usage": {"total_input_tokens": n_in, "total_output_tokens": n_out, "total_tokens": n_in + n_out}})

@app.get("/health")                # Module 9: lets Docker and compose check that the model is loaded
def health():
    return {"status": "ok", "model": MODEL_ID}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=os.environ.get("HOST", "127.0.0.1"), port=int(os.environ.get("PORT", "8800")), log_level="warning")

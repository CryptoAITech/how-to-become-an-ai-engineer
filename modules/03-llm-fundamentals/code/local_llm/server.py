"""Local stand-in server for the Module 3 recordings.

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
It is NOT the real OpenAI, Anthropic or Gemini service, and it ignores the model name
for routing. Answers come from the local model with greedy decoding (repeatable).
"""
import json, threading, time, uuid
import torch
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse, StreamingResponse
from transformers import AutoModelForCausalLM, AutoTokenizer, TextIteratorStreamer

MODEL_ID = "Qwen/Qwen2.5-0.5B-Instruct"
torch.manual_seed(0); torch.set_num_threads(6)
tok = AutoTokenizer.from_pretrained(MODEL_ID)
model = AutoModelForCausalLM.from_pretrained(MODEL_ID, dtype=torch.float32).eval()
LOCK = threading.Lock()
app = FastAPI()

def to_messages(system, items):
    msgs = [{"role": "system", "content": system}] if system else []
    if isinstance(items, str):
        return msgs + [{"role": "user", "content": items}]
    for m in items:
        c = m.get("content", "")
        if isinstance(c, list):
            c = "".join(p.get("text", "") for p in c if isinstance(p, dict))
        msgs.append({"role": m.get("role", "user"), "content": c})
    return msgs

def encode(msgs):
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    return ids["input_ids"]

def generate(msgs, max_new):
    ids = encode(msgs)
    with LOCK, torch.no_grad():
        out = model.generate(ids, attention_mask=torch.ones_like(ids), max_new_tokens=max_new, do_sample=False)
    new = out[0, ids.shape[1]:]
    stop = "max_tokens" if len(new) >= max_new and new[-1].item() != tok.eos_token_id else "end"
    return tok.decode(new, skip_special_tokens=True).strip(), ids.shape[1], len(new), stop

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

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8800, log_level="warning")

"""Project 2: a research agent with guardrails (web search, a notes database, email drafts)."""
import json, re, sqlite3, sys, time, pathlib, urllib.parse, urllib.request
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "lesson_6_5"))
from nw6 import client, MODEL, cut
from tracelog import Trace

HERE = pathlib.Path(__file__).parent
notes = sqlite3.connect(HERE / "notes.db"); notes.execute("CREATE TABLE IF NOT EXISTS notes (topic TEXT, note TEXT)")

def web_search(query: str) -> str:               # real search: the public Wikipedia API, no key needed
    url = "https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(
        {"action": "query", "list": "search", "srsearch": query, "format": "json", "srlimit": 3})
    req = urllib.request.Request(url, headers={"User-Agent": "NorthwindCourseDemo/1.0"})
    hits = json.load(urllib.request.urlopen(req, timeout=10))["query"]["search"]
    return json.dumps([{"title": h["title"], "snippet": re.sub("<[^>]+>", "", h["snippet"])} for h in hits])

def read_notes(topic: str) -> str:
    return json.dumps([n for (n,) in notes.execute("SELECT note FROM notes WHERE topic = ?", (topic.lower(),))])

def save_note(topic: str, note: str) -> str:
    notes.execute("INSERT INTO notes VALUES (?, ?)", (topic.lower(), note)); notes.commit(); return '{"saved": true}'

def draft_email(to: str, subject: str, body: str) -> str:
    f = HERE / "drafts" / f"{int(time.time() * 1000)}.txt"; f.parent.mkdir(exist_ok=True)
    f.write_text(f"To: {to}\nSubject: {subject}\n\n{body}\n"); return json.dumps({"saved": f.name})

FUNCS = {"web_search": web_search, "read_notes": read_notes, "save_note": save_note, "draft_email": draft_email}
WRITES = {"save_note", "draft_email"}            # every write waits for a human
def tool(name, desc, **props):
    return {"type": "function", "name": name, "description": desc, "parameters": {"type": "object",
            "properties": {k: {"type": "string", "description": v} for k, v in props.items()}, "required": list(props)}}
TOOLS = [tool("web_search", "Search the web (Wikipedia) for facts.", query="what to search for"),
         tool("read_notes", "Read saved research notes on a topic.", topic="one or two words"),
         tool("save_note", "Save a one-sentence research note.", topic="one or two words", note="the fact"),
         tool("draft_email", "Save an email draft (never sent).", to="name@example.com", subject="subject", body="text")]
SYSTEM = "You are a research assistant. Search before you answer, and cite the article title."

def run(question, approve, max_steps=4, max_tokens=5000, max_calls=3):
    trace, history, used, calls_made = Trace(question, HERE / "traces"), [{"role": "user", "content": question}], 0, 0
    for step in range(1, max_steps + 1):
        r = client.responses.create(model=MODEL, instructions=SYSTEM, input=history, tools=TOOLS,
                                    tool_choice="required" if step == 1 else "auto", max_output_tokens=400)
        used += r.usage.total_tokens
        calls = [o for o in r.output if o.type == "function_call"]
        if not calls: return r.output_text, used, trace.save(r.output_text)
        for c in calls:
            calls_made += 1
            if c.name not in FUNCS: out = trace.fail("blocked", f"{c.name} is not on the allowlist")
            elif calls_made > max_calls: out = trace.fail("budget", f"more than {max_calls} tool calls")
            elif c.name in WRITES and not approve(c.name, json.loads(c.arguments)): out = trace.fail("denied", f"human said no to {c.name}")
            else:
                try: out = FUNCS[c.name](**json.loads(c.arguments))
                except Exception as e: out = trace.fail("tool_error", str(e))
            trace.log(step=step, tool=c.name, args=c.arguments, result=out[:200])
            print(f"  step {step}: {c.name}({cut(c.arguments, 32)}) -> {cut(out, 44)}")
            history += [c, {"type": "function_call_output", "call_id": c.call_id, "output": out}]
        if used > max_tokens: trace.fail("budget", f"{used} tokens"); return "Stopped: token budget.", used, trace.save("budget")
    trace.fail("budget", f"{max_steps} steps"); return "Stopped: step limit.", used, trace.save("steps")

# The same assistant and the same Module 7 eval set, with the model served by Ollama instead of the stand-in server.
import sys, json, time, statistics as st
sys.path[:0] = ["app", "evals"]
from checks import check
from llm import client
from router import route

OLLAMA = (client("http://127.0.0.1:11434/v1", "ollama"), "chat", "qwen2.5-0.5b")   # the key is required but ignored
cases = [json.loads(l) for l in open("evals/cases.jsonl")]
rows = []
for c in cases:
    t0 = time.perf_counter(); out = route(c["question"], OLLAMA)
    ok, _ = check(c, {"answer": out["answer"], "sources": out.get("sources", [])})
    rows.append(dict(id=c["id"], passed=ok, ms=(time.perf_counter() - t0) * 1000, answer=out["answer"]))
json.dump(rows, open("_runs/ollama.json", "w"), indent=0)
ms = sorted(r["ms"] for r in rows)
print(f"ollama qwen2.5-0.5b (4-bit)   passed {sum(r['passed'] for r in rows)}/60   p50 {st.median(ms):.0f} ms"
      f"   p95 {ms[int(0.95 * len(ms)) - 1]:.0f} ms")

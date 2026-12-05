# Model routing on the Module 7 eval set: small only, large only, and the cascade (small first, large if needed).
import sys, json, time, statistics as st
sys.path[:0] = ["app", "evals"]
from checks import check
from costs import cost
from llm import client
from router import route

SMALL = (client("http://127.0.0.1:8800/v1", "local"), "responses", "qwen2.5-0.5b-instruct")
LARGE = (client("http://127.0.0.1:8801/v1", "local"), "responses", "qwen2.5-1.5b-instruct")
size_of = lambda m: "large" if "1.5b" in m else "small"
cases = [json.loads(l) for l in open("evals/cases.jsonl")]
setups = {"small only": (SMALL, None), "large only": (LARGE, None), "cascade": (SMALL, LARGE)}
print(f"{'setup':<12}{'passed':>8}{'escalated':>11}{'$ per 1k':>10}{'p50 ms':>8}{'p95 ms':>8}")
for name, (first, second) in setups.items():
    rows = []
    for c in cases:
        t0 = time.perf_counter(); out = route(c["question"], first, second)
        ms = (time.perf_counter() - t0) * 1000
        ok, why = check(c, {"answer": out["answer"], "sources": out.get("sources", [])})
        rows.append(dict(id=c["id"], passed=ok, escalated=out["escalated"], usd=cost(out, size_of), ms=ms,
                         answer=out["answer"], model=out["model"]))
    json.dump(rows, open(f"_runs/route_{name.replace(' ', '_')}.json", "w"), indent=0)
    ms = sorted(r["ms"] for r in rows)
    print(f"{name:<12}{sum(r['passed'] for r in rows):>5}/60{sum(bool(r['escalated']) for r in rows):>11}"
          f"{1000 * st.mean(r['usd'] for r in rows):>10.3f}{st.median(ms):>8.0f}{ms[int(0.95 * len(ms)) - 1]:>8.0f}")

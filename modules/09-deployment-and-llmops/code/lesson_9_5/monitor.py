# Read the API's JSON request logs and check them against alert thresholds.
import json, sys, statistics as st
ALERTS = {"error rate %": 5, "p95 latency ms": 8000, "cost per 1k requests $": 0.50}   # page someone above these
logs = [json.loads(l) for l in open(sys.argv[1]) if l.startswith("{")]
ok = [r for r in logs if r["status"] == 200]
ms = sorted(r["ms"] for r in ok)
now = {"error rate %": 100 * sum(r["status"] >= 500 for r in logs) / len(logs),
       "p95 latency ms": ms[int(0.95 * len(ms)) - 1],
       "cost per 1k requests $": 1000 * sum(r["cost_usd"] for r in logs) / len(logs)}
print(f"{len(logs)} requests  p50 {st.median(ms):.0f} ms  cache hits {sum(bool(r['cached']) for r in ok)}  "
      f"errors {sum(r['status'] >= 500 for r in logs)}")
for name, limit in ALERTS.items():
    state = "FIRING" if now[name] > limit else "ok"
    print(f"{name:<24}{now[name]:>9.2f}   limit {limit:<6} {state}")

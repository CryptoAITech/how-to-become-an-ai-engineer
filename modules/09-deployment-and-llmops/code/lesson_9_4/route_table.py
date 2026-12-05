# The routing table from the saved runs of route_eval.py (60 Module 7 cases per setup), plus what got escalated.
import json, statistics as st
from collections import Counter
print(f"{'setup':<12}{'passed':>8}{'escalated':>11}{'$ per 1k':>10}{'p50 ms':>8}{'p95 ms':>8}")
for name in ["small only", "large only", "cascade"]:
    rows = json.load(open(f"_runs/route_{name.replace(' ', '_')}.json"))
    ms = sorted(r["ms"] for r in rows)
    print(f"{name:<12}{sum(r['passed'] for r in rows):>5}/60{sum(bool(r['escalated']) for r in rows):>11}"
          f"{1000 * st.mean(r['usd'] for r in rows):>10.3f}{st.median(ms):>8.0f}{ms[int(0.95 * len(ms)) - 1]:>8.0f}")
why = Counter(r["escalated"] for r in rows if r["escalated"])
for reason, n in why.most_common(): print(f"  escalated {n:>2}x: {reason}")

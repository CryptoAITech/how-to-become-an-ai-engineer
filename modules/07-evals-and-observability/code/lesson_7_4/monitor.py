"""Online monitoring: read production traces, report latency and refusal rate, and send a
random sample of answered traces to the judge (no reference answers exist in production)."""
import json, random, statistics, sys
sys.path.insert(0, "../evals")
from datetime import datetime
from checks import refused
from judge import judge

def ms(s):
    t = lambda x: datetime.fromisoformat(x.replace("Z", "+00:00"))
    return (t(s["end_time"]) - t(s["start_time"])).total_seconds() * 1000

spans = [json.loads(l) for l in open("traces.jsonl")]
asks = [s for s in spans if s["name"] == "ask"]
lat = sorted(ms(s) for s in asks)
p = lambda q: lat[min(len(lat) - 1, int(q * len(lat)))]                 # nearest-rank percentile (Module 2)
answers = [(s["attributes"]["input.question"], s["attributes"]["output.answer"], s["context"]["trace_id"]) for s in asks]
print(f"traces {len(asks)}   p50 {p(0.50):.0f} ms   p95 {p(0.95):.0f} ms   mean {statistics.mean(lat):.0f} ms")
print(f"refused {sum(refused(a) for _, a, _ in answers)}/{len(answers)}")

sources = {}                                                             # the retrieved sections of each trace
for s in spans:
    if s["name"] == "retrieve": sources[s["context"]["trace_id"]] = s["attributes"]["retrieval.sections"]
from hybrid import cs
text = {c["section"]: c["text"] for c in cs}
random.seed(7)
sample = random.sample([x for x in answers if not refused(x[1])], 5)    # judge a sample, not everything
print("judge on a random sample of 5 answered traces:")
for q, a, tid in sample:
    row = dict(question=q, answer=a, sources=[text[n] for n in sources[tid]])
    ok = judge(row, case=None, model="big")
    print(f"  {'PASS' if ok else 'FAIL'}  {q[:38]:<38}  {a[:38]}")

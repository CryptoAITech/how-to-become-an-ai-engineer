# Print each trace in traces.jsonl as a tree, with timings and the attributes we recorded.
import json
from collections import defaultdict

spans = [json.loads(l) for l in open("traces.jsonl")]
kids = defaultdict(list)
for s in spans: kids[s["parent_id"]].append(s)

def ms(s):
    from datetime import datetime
    t = lambda x: datetime.fromisoformat(x.replace("Z", "+00:00"))
    return (t(s["end_time"]) - t(s["start_time"])).total_seconds() * 1000

def show(s, depth=0):
    a = s["attributes"]
    keep = {k: v for k, v in a.items() if k.startswith(("retrieval.top", "gen_ai.usage", "output"))}
    extra = "  " + "  ".join(f"{k.split('.')[-1]}={str(v)[:44]}" for k, v in keep.items()) if keep else ""
    print(f"{'  ' * depth}{s['name']:<10} {ms(s):6.0f} ms{extra}")
    for k in sorted(kids[s["context"]["span_id"]], key=lambda x: x["start_time"]): show(k, depth + 1)

for root in kids[None]:
    print(f"trace {root['context']['trace_id'][2:10]}  question={root['attributes']['input.question']!r}")
    show(root, 1)

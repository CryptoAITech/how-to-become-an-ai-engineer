# Route the 60 held-out test tickets with the fine-tuned adapter.
import sys, json
for p in ["common", "lesson_8_3"]: sys.path.insert(0, p)
from model import load, chat
from prepare import example
from route import load as data, parse, score

tok, model = load(adapter=sys.argv[1])
rows = []
for t in data("test_tickets.jsonl"):
    reply, n, ms = chat(tok, model, example(tok, t["ticket"]))
    rows.append(dict(id=t["id"], queue=t["queue"], reply=reply, pred=parse(reply), tokens=n, ms=ms))
name = sys.argv[2] if len(sys.argv) > 2 else "fine_tuned"
json.dump(rows, open(f"_runs/{name}.json", "w"), indent=0)
s = score(rows)
print(f"fine-tuned  {s['correct']}/{s['n']} correct  {s['invalid']} invalid  "
      f"{s['tokens']:.0f} prompt tokens  p50 {s['p50']:.0f} ms")
for r in rows:
    if r["pred"] != r["queue"]: print(f"  {r['id']}  expected {r['queue']:<12} got {r['reply']}")

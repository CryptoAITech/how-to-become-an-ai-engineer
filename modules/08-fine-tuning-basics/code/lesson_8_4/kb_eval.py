# Run the Module 7 eval set closed-book (no retrieval), graded by the same Module 7 code checks.
import sys, json, glob
for p in ["common", "lesson_8_3", "lesson_8_4", "evals"]: sys.path.insert(0, p)
from model import load, chat
from prepare import example
from checks import check
from kb_finetune import KB_SYSTEM

name, adapter = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else None)
KB = " ".join(open(f).read() for f in sorted(glob.glob("kb/*.md")))   # number check: anything in the help center counts
tok, model = load(adapter=adapter)
cases = [json.loads(l) for l in open("evals/cases.jsonl")]
rows, by = [], {}
for c in cases:
    answer, n, ms = chat(tok, model, example(tok, c["question"], system=KB_SYSTEM), max_new_tokens=60)
    ok, why = check(c, {"answer": answer, "sources": [KB]})
    rows.append(dict(id=c["id"], type=c["type"], question=c["question"], answer=answer,
                     passed=ok, reason=why, ms=ms))
    by.setdefault(c["type"], []).append(ok)
json.dump(rows, open(f"_runs/kb_{name}.json", "w"), indent=0)
by["overall"] = [r["passed"] for r in rows]
for t, v in by.items(): print(f"{t:<13} {sum(v):>2}/{len(v)}  {100*sum(v)/len(v):3.0f}%")

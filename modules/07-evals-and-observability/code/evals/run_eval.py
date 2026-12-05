"""Runs the assistant on every case in cases.jsonl and grades each answer with the code checks.
Usage: python run_eval.py [version]   (default: $APP_VERSION, else ACTIVE; writes runs/<version>.jsonl)"""
import json, os, sys
from collections import defaultdict
from pathlib import Path
from checks import check

HERE = Path(__file__).parent
def load_cases(): return [json.loads(l) for l in open(HERE / "cases.jsonl")]

def run(version, cases):
    from rag import ask                                   # imported here so grading old runs needs no model
    rows = []
    for c in cases:
        out = ask(c["question"], version)
        ok, why = check(c, out)
        rows.append(dict(id=c["id"], type=c["type"], question=c["question"], answer=out["answer"],
                         source=out["source"], sources=out["sources"], ms=out["ms"], passed=ok, reason=why))
    return rows

def table(rows):
    by = defaultdict(list)
    for r in rows: by[r["type"]].append(r["passed"])
    for t, v in by.items(): print(f"  {t:<13} {sum(v):>2}/{len(v):<3} {sum(v)/len(v):6.0%}")
    score = sum(r["passed"] for r in rows) / len(rows)
    print(f"  {'overall':<13} {sum(r['passed'] for r in rows):>2}/{len(rows):<3} {score:6.0%}")
    return score

if __name__ == "__main__":
    from versions import ACTIVE
    version = sys.argv[1] if len(sys.argv) > 1 else os.environ.get("APP_VERSION", ACTIVE)
    rows = run(version, load_cases())
    (HERE / "runs").mkdir(exist_ok=True)
    with open(HERE / "runs" / f"{version}.jsonl", "w") as f:
        for r in rows: f.write(json.dumps(r) + "\n")
    print(f"version {version}: {len(rows)} cases")
    table(rows)

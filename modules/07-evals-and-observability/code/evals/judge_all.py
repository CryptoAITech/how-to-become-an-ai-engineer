"""Runs each judge setup on every answered row of the v1 and v2 runs and saves the verdicts
to judged/<setup>.jsonl, so calibrate.py can compare them with the hand labels."""
import json, sys, time
from pathlib import Path
from checks import refused
from judge import judge
from run_eval import load_cases

SETUPS = {"small+ref": ("small", True), "big": ("big", False), "big+ref": ("big", True)}
cases = {c["id"]: c for c in load_cases()}
rows, seen = [], set()
for v in ("v1", "v2"):
    for r in map(json.loads, open(f"runs/{v}.jsonl")):
        if refused(r["answer"]) or (r["id"], r["answer"]) in seen: continue    # judge answered rows, once each
        seen.add((r["id"], r["answer"])); rows.append(dict(r, version=v))
Path("judged").mkdir(exist_ok=True)
for name in sys.argv[1:] or SETUPS:
    model, ref = SETUPS[name]; t0 = time.time()
    with open(f"judged/{name}.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(dict(version=r["version"], id=r["id"], judge_pass=judge(r, cases[r["id"]], model, ref))) + "\n")
    print(f"{name:<10} judged {len(rows)} answers in {time.time() - t0:.0f} s")

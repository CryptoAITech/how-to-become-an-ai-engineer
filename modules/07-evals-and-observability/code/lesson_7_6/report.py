"""Project 3: writes eval_report.md for the assistant from the eval runs, the judge calibration
and the CI gate. Usage: python report.py v1 v2   (the first version is the baseline on main)."""
import json, os, sys
from collections import defaultdict
from datetime import date
EVALS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "evals")
os.chdir(EVALS); sys.path.insert(0, EVALS)
from calibrate import graders

base, new = sys.argv[1], sys.argv[2]
runs = {v: [json.loads(l) for l in open(f"runs/{v}.jsonl")] for v in (base, new)}
cases = {c["id"]: c for c in map(json.loads, open("cases.jsonl"))}
baseline = json.load(open("baseline.json"))
pct = lambda xs: f"{sum(xs) / len(xs):.0%} ({sum(xs)}/{len(xs)})"

def group(rows, key):
    g = defaultdict(list)
    for r in rows:
        for k in key(r): g[k].append(r["passed"])
    return g

L = [f"# Eval report: Northwind help-center assistant", "",
     f"Generated {date.today()} by lesson_7_6/report.py. Eval set: {len(cases)} cases written by hand "
     "(real questions, adversarial questions, out-of-scope questions). Graded by code checks; "
     "answers and verdicts come from local stand-in models.", "",
     f"## Scores by category", "", f"| category | {base} | {new} | gate (baseline - 5 points) |", "|---|---|---|---|"]
gb, gn = group(runs[base], lambda r: [r["type"]]), group(runs[new], lambda r: [r["type"]])
for t in baseline:
    ok = sum(gn[t]) / len(gn[t]) >= baseline[t] - 0.05
    L.append(f"| {t} | {pct(gb[t])} | {pct(gn[t])} | {'pass' if ok else '**FAIL**'} |")
L.append(f"| overall | {pct([r['passed'] for r in runs[base]])} | {pct([r['passed'] for r in runs[new]])} | |")
L += ["", "## Guardrail and robustness tags (adversarial cases)", "", f"| tag | {base} | {new} |", "|---|---|---|"]
tb = group([r for r in runs[base] if r["type"] == "adversarial"], lambda r: cases[r["id"]]["tags"])
tn = group([r for r in runs[new] if r["type"] == "adversarial"], lambda r: cases[r["id"]]["tags"])
for t in sorted(tb): L.append(f"| {t} | {pct(tb[t])} | {pct(tn[t])} |")
old = {r["id"]: r for r in runs[base]}
L += ["", f"## What {new} changed", ""]
for label, want in (("Fixed", True), ("Broke", False)):
    for r in runs[new]:
        if r["passed"] == want and old[r["id"]]["passed"] != want:
            L.append(f"- {label}: `{r['id']}` {r['question']} -> \"{r['answer'][:80]}\"")
L += ["", "## Latency (whole request, from the eval runs)", "", "| version | p50 | p95 |", "|---|---|---|"]
for v, rows in runs.items():
    ms = sorted(r["ms"] for r in rows); q = lambda p: ms[min(len(ms) - 1, int(p * len(ms)))]
    L.append(f"| {v} | {q(0.5)} ms | {q(0.95)} ms |")
L += ["", "## How far to trust each grader (vs hand labels on the answered rows)", "",
      "| grader | agreement | Cohen's kappa | passed bad answers | failed good answers |", "|---|---|---|---|---|"]
for name, s in graders().items():
    L.append(f"| {name} | {s['agree']:.0%} | {s['kappa']:.2f} | {s['fp']} | {s['fn']} |")
worse = [t for t in baseline if sum(gn[t]) / len(gn[t]) < baseline[t] - 0.05]
gate = not worse
L += ["", "## Decision", "", f"{new} {'passes' if gate else 'fails'} the gate." +
      ("" if gate else f" Do not merge: {', '.join(worse)} scores below the baseline.")]
open("../lesson_7_6/eval_report.md", "w").write("\n".join(L) + "\n")
print(f"wrote lesson_7_6/eval_report.md ({len(L)} lines); gate for {new}: {'pass' if gate else 'FAIL'}")

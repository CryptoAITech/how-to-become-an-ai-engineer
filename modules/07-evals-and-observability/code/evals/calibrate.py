"""How far can we trust each grader? Compare its verdicts with the hand labels on the same answers."""
import json
from pathlib import Path

human = {(l["version"], l["id"]): l["label"] == "pass" for l in map(json.loads, open("labels.jsonl"))}

def stats(verdicts):
    pairs = [(human[k], v) for k, v in verdicts.items()]
    n = len(pairs)
    tp = sum(h and j for h, j in pairs); tn = sum(not h and not j for h, j in pairs)
    fp = sum(not h and j for h, j in pairs); fn = sum(h and not j for h, j in pairs)
    po = (tp + tn) / n                                                      # observed agreement
    pe = ((tp + fp) * (tp + fn) + (tn + fn) * (tn + fp)) / n ** 2           # agreement expected by chance
    kappa = (po - pe) / (1 - pe) if pe < 1 else 0.0                         # Cohen's kappa
    return dict(n=n, agree=po, kappa=kappa, fp=fp, fn=fn)

def graders():
    judged = sorted(Path("judged").glob("*.jsonl"))
    keys = {(r["version"], r["id"]) for r in map(json.loads, open(judged[0]))}
    code = {}
    for v in ("v1", "v2"):
        for r in map(json.loads, open(f"runs/{v}.jsonl")):
            if (v, r["id"]) in keys: code[(v, r["id"])] = r["passed"]
    out = {"code checks": stats(code)}
    for p in judged:
        out[p.stem] = stats({(r["version"], r["id"]): r["judge_pass"] for r in map(json.loads, open(p))})
    return out

if __name__ == "__main__":
    for name, s in graders().items():
        print(f"{name:<12} n={s['n']:<3} agree {s['agree']:4.0%}  kappa {s['kappa']:5.2f}   "
              f"passed bad answers {s['fp']:>2}   failed good answers {s['fn']:>2}")

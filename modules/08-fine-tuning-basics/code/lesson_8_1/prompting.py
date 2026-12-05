# Rung 1 of the ladder: just ask. Zero-shot, then with routing rules, then with examples.
import sys, json; sys.path.insert(0, "common")
from model import load, chat
from route import QUEUES, GUIDE, load as data, parse, score

SYSTEM = ("You route customer support tickets for Northwind, an electronics store. "
          "Reply with exactly one queue name: " + ", ".join(QUEUES) + ".")
RULES = SYSTEM + "\nRouting rules:\n" + GUIDE

def few_shot(train, k=2):                      # k examples per queue, as earlier chat turns
    shots = []
    for q in QUEUES:
        for r in [r for r in train if r["queue"] == q][:k]:
            shots += [{"role": "user", "content": r["ticket"]}, {"role": "assistant", "content": q}]
    return shots

def run(name, make_messages, tok, model, test):
    rows = []
    for t in test:
        reply, n, ms = chat(tok, model, make_messages(t["ticket"]))
        rows.append(dict(id=t["id"], queue=t["queue"], reply=reply, pred=parse(reply), tokens=n, ms=ms))
    json.dump(rows, open(f"_runs/{name}.json", "w"), indent=0)
    s = score(rows)
    print(f"{name:<11} {s['correct']:>2}/{s['n']} correct  {s['invalid']:>2} invalid  "
          f"{s['tokens']:>4.0f} prompt tokens  p50 {s['p50']:.0f} ms")
    return rows

if __name__ == "__main__":
    tok, model = load()
    test, shots = data("test_tickets.jsonl"), few_shot(data("train.jsonl"))
    which = sys.argv[1:] or ["zero_shot", "rules", "few_shot"]
    M = {"zero_shot": lambda t: [{"role": "system", "content": SYSTEM}, {"role": "user", "content": t}],
         "rules":     lambda t: [{"role": "system", "content": RULES}, {"role": "user", "content": t}],
         "few_shot":  lambda t: [{"role": "system", "content": RULES}] + shots + [{"role": "user", "content": t}]}
    for w in which: run(w, M[w], tok, model, test)

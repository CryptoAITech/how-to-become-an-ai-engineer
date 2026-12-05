# The RAG version of classification: find the most similar labelled tickets, and show them as examples.
import sys, json, time
for p in ["common", "lesson_8_1"]: sys.path.insert(0, p)
from collections import Counter
from sentence_transformers import SentenceTransformer
from route import load as data, parse, score
from prompting import RULES

train, test = data("train.jsonl"), data("test_tickets.jsonl")
emb = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
T = emb.encode([r["ticket"] for r in train], normalize_embeddings=True)

def nearest(ticket, k):
    t0 = time.perf_counter()
    sims = T @ emb.encode([ticket], normalize_embeddings=True)[0]
    return [train[i] for i in sims.argsort()[::-1][:k]], (time.perf_counter() - t0) * 1000

def knn(k=5):                                  # no LLM at all: majority vote of the 5 nearest tickets
    rows = []
    for t in test:
        near, ms = nearest(t["ticket"], k)
        vote = Counter(r["queue"] for r in near).most_common(1)[0][0]
        rows.append(dict(id=t["id"], queue=t["queue"], pred=vote, tokens=0, ms=ms))
    return rows

def retrieved(tok, model, k=6):                # the LLM, with the 6 most similar tickets as examples
    from model import chat
    rows = []
    for t in test:
        near, ems = nearest(t["ticket"], k)
        shots = [m for r in near for m in ({"role": "user", "content": r["ticket"]},
                                           {"role": "assistant", "content": r["queue"]})]
        msgs = [{"role": "system", "content": RULES}] + shots + [{"role": "user", "content": t["ticket"]}]
        reply, n, ms = chat(tok, model, msgs)
        rows.append(dict(id=t["id"], queue=t["queue"], reply=reply, pred=parse(reply), tokens=n, ms=ms + ems))
    return rows

if __name__ == "__main__":
    from model import load
    for name, rows in [("knn_vote", knn()), ("retrieved", retrieved(*load()))]:
        json.dump(rows, open(f"_runs/{name}.json", "w"), indent=0); s = score(rows)
        print(f"{name:<11} {s['correct']:>2}/{s['n']} correct  {s['invalid']:>2} invalid  "
              f"{s['tokens']:>4.0f} prompt tokens  p50 {s['p50']:.0f} ms")

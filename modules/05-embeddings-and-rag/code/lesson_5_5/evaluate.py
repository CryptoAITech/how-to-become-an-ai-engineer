import time
from hybrid import hybrid, keyword, texts, vector
from questions import IN_SCOPE
from rerank import search

methods = {"keyword (BM25)": keyword, "vector": vector, "hybrid": hybrid,
           "hybrid + rerank": lambda q: [i for i, _ in search(q)]}
for name, method in methods.items():
    top1 = top3 = 0; t = time.perf_counter()
    for q, must_contain in IN_SCOPE:
        found = method(q)
        top1 += must_contain in texts[found[0]]
        top3 += any(must_contain in texts[i] for i in found[:3])
    ms = (time.perf_counter() - t) * 1000 / len(IN_SCOPE)
    print(f"{name:16} hit@1 {top1:2}/{len(IN_SCOPE)}   hit@3 {top3:2}/{len(IN_SCOPE)}   {ms:5.1f} ms per query")

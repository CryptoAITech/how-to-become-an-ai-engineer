import re

from rank_bm25 import BM25Okapi

from .nw import chunks, embed

cs = chunks()
texts = [c["text"] for c in cs]
def words(t): return re.findall(r"[a-z0-9]+(?:-[0-9]+)?", t.lower())      # keeps codes like e-402 whole
bm25 = BM25Okapi([words(t) for t in texts])                                 # keyword index
vecs = embed(texts)                                                          # vector index

def keyword(q, k=10): return list(bm25.get_scores(words(q)).argsort()[::-1][:k])
def vector(q, k=10):  return list((vecs @ embed([q])[0]).argsort()[::-1][:k])

def hybrid(q, k=10, c=60):
    """Reciprocal rank fusion: add 1 / (c + rank) from each list, so a chunk ranked high in either list rises."""
    fused = {}
    for ranked in (keyword(q), vector(q)):
        for rank, i in enumerate(ranked):
            fused[i] = fused.get(i, 0) + 1 / (c + rank + 1)
    return sorted(fused, key=fused.get, reverse=True)[:k]

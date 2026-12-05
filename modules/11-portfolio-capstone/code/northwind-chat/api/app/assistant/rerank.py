from sentence_transformers import CrossEncoder

from .hybrid import hybrid, texts

reranker = CrossEncoder("cross-encoder/ms-marco-MiniLM-L6-v2", device="cpu")   # reads question and chunk together

def search(q, k=3):
    candidates = hybrid(q, k=10)                                      # fast and broad: top 10
    scores = reranker.predict([(q, texts[i]) for i in candidates])    # slower and precise: score each pair
    best = scores.argsort()[::-1][:k]
    return [(candidates[j], float(scores[j])) for j in best]          # (chunk index, relevance score)

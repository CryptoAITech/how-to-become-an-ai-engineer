import numpy as np

words = ["Paris", "Lyon", "France", "pizza"]
logits = np.array([6.0, 3.5, 3.0, 0.5])
p = np.exp(logits - logits.max())
p = p / p.sum()

def top_p(probs, cutoff):
    order = np.argsort(-probs)  # most likely first
    cum = np.cumsum(probs[order])  # running total
    keep = order[: np.searchsorted(cum, cutoff) + 1]
    return [words[i] for i in keep]

print("top_p 0.90 keeps:", top_p(p, 0.90))
print("top_p 0.99 keeps:", top_p(p, 0.99))

import numpy as np
from collections import Counter

words = ["Paris", "Lyon", "France", "pizza"]
logits = np.array([6.0, 3.5, 3.0, 0.5])
rng = np.random.default_rng(42)

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

for T in [0.2, 1.0, 2.0]:
    picks = rng.choice(words, size=1000, p=softmax(logits / T)).tolist()
    print(f"T={T}:", dict(Counter(picks).most_common()))

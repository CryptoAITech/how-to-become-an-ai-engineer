import numpy as np

words = ["Paris", "Lyon", "France", "pizza"]
logits = np.array([6.0, 3.5, 3.0, 0.5])

def softmax(z):
    e = np.exp(z - z.max())
    return e / e.sum()

for T in [0.2, 1.0, 2.0]:
    p = softmax(logits / T)  # temperature divides the logits
    print(f"T={T}: " + "  ".join(f"{w} {pi:.2f}" for w, pi in zip(words, p)))

import numpy as np

# "The capital of France is ..." -> raw scores (logits) for 4 candidate words
words = ["Paris", "Lyon", "France", "pizza"]
logits = np.array([6.0, 3.5, 3.0, 0.5])

def softmax(z):
    e = np.exp(z - z.max())  # subtract the max for numerical safety
    return e / e.sum()

p = softmax(logits)
for w, pi in zip(words, p):
    print(f"{w:7s} {pi:.3f}")
print("sum =", round(float(p.sum()), 3))

import numpy as np

short = np.array([1.0, 2.0])
longer = np.array([10.0, 20.0])  # same direction, 10x longer
other = np.array([2.0, -1.0])  # at a right angle to short

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print("dot(short, longer) =", float(np.dot(short, longer)))
print("cos(short, longer) =", round(float(cosine(short, longer)), 3))
print("cos(short, other)  =", round(float(cosine(short, other)), 3))

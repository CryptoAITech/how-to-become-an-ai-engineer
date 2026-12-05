import numpy as np

# Toy 3-number "embeddings": [about pets, about food, about money]
cat = np.array([0.9, 0.1, 0.0])
kitten = np.array([0.8, 0.2, 0.1])
pizza = np.array([0.1, 0.9, 0.2])

def cosine(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

print("dot(cat, kitten) =", round(float(np.dot(cat, kitten)), 3))
print("length of cat    =", round(float(np.linalg.norm(cat)), 3))
print("cos(cat, kitten) =", round(float(cosine(cat, kitten)), 3))
print("cos(cat, pizza)  =", round(float(cosine(cat, pizza)), 3))

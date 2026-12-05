import numpy as np

docs = ["How to reset your password", "Refund policy for orders",
        "Change the email on your account", "Shipping times and tracking"]
# toy 4-number vectors: [account, money, shipping, login]
D = np.array([[0.6, 0.0, 0.0, 0.8],
              [0.1, 0.9, 0.3, 0.0],
              [0.9, 0.0, 0.0, 0.3],
              [0.0, 0.2, 0.95, 0.0]])
query = np.array([0.3, 0.0, 0.0, 0.9])  # "I can't log in"

D = D / np.linalg.norm(D, axis=1, keepdims=True)  # every row: length 1
q = query / np.linalg.norm(query)
scores = D @ q  # with unit vectors, dot product = cosine
for i in np.argsort(-scores):
    print(f"{scores[i]:.3f}  {docs[i]}")

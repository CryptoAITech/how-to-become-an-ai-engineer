from nw import embed

texts = ["How do I return a laptop?", "Can I send my computer back?", "The weather is lovely today."]
vecs = embed(texts)
print("shape:", vecs.shape)                    # 3 texts, 384 numbers each
print("first 5 numbers:", vecs[0][:5].round(3))

sims = vecs @ vecs.T                          # unit vectors: dot product = cosine similarity
for i in (1, 2):
    print(f"{sims[0, i]:.2f}  {texts[0]!r} vs {texts[i]!r}")

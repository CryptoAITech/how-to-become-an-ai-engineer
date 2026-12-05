prompt = "  Summarize this article in 3 bullet points.  "
clean = prompt.strip()                 # remove outer spaces
print(clean.lower())
print(clean.split()[:3])               # first 3 words
print(" | ".join(["llm", "rag", "agents"]))
print(clean.replace("3", "5"))
print(clean[:9], len(clean))           # slice + length
print("bullet" in clean)

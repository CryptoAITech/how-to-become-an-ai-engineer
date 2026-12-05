import tiktoken
enc = tiktoken.get_encoding("o200k_base")
def n(text): return len(enc.encode(text))

WINDOW, RESERVE_OUT = 512, 300             # a deliberately tiny budget, to make the point
system = "You are Northwind's support assistant. Answer using only the documents."
history = "user: Hi, I bought a laptop last week.\nassistant: Great, how can I help?"
question = "How many days do I have to return a laptop?"
docs = ["returns", "warranty", "stores", "shipping", "accounts"]   # ranked by relevance

used = n(system) + n(history) + n(question) + RESERVE_OUT
print(f"fixed parts: {used} tokens (system {n(system)}, history {n(history)}, question {n(question)}, answer {RESERVE_OUT})")
for d in docs:
    t = n(open(f"docs/{d}.txt").read())
    if used + t > WINDOW:
        print(f"  skip {d:9} {t:3} tokens (would reach {used + t})"); continue
    used += t; print(f"  add  {d:9} {t:3} tokens -> {used}/{WINDOW}")

from chunkers import STRATEGIES, enc

for name, make in STRATEGIES.items():
    cs = make()
    sizes = [len(enc.encode(c["text"])) for c in cs]
    print(f"{name:17} {len(cs):3} chunks, {min(sizes)} to {max(sizes)} tokens")

fixed = STRATEGIES["fixed 60 tokens"]()
print("\nfixed chunk 3 starts:", repr(fixed[3]["text"][:60]))
heading = STRATEGIES["by heading"]()
print("heading chunk 3 starts:", repr(heading[3]["text"][:60]))

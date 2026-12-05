import tiktoken

enc = tiktoken.get_encoding("o200k_base")  # tiktoken's tokenizer for GPT-5

for text in ["Hello world", "unbelievable", "tokenization", "2026-12-04", "¿Dónde está?"]:
    ids = enc.encode(text)
    pieces = [enc.decode([i]) for i in ids]
    print(f"{text!r:16} {len(ids)} tokens  {pieces}")

print(enc.encode("Hello world"))  # what the model really sees: numbers

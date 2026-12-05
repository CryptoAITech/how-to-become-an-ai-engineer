import tiktoken
from transformers import AutoTokenizer

gpt = tiktoken.get_encoding("o200k_base")
qwen = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")

samples = {"english": open("sample.txt").read(),
           "json": '{"user_id": 48213, "plan": "pro", "renews": "2027-01-15"}',
           "spanish": "El modelo lee tokens, no palabras, y cobra por cada uno."}
for kind, text in samples.items():
    a, b = len(gpt.encode(text)), len(qwen.encode(text))
    print(f"{kind:8} {len(text):4} chars | o200k_base {a:4} | Qwen2.5 {b:4}"
          f" | {len(text) / a:.1f} chars/token")

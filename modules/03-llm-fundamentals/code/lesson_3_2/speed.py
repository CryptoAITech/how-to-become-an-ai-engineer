import time
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen2.5-0.5B-Instruct"   # open weights: downloaded, runs locally
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

msgs = [{"role": "user", "content": "Explain what an API is in three sentences."}]
ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors="pt", return_dict=True)
start = time.perf_counter()
out = model.generate(**ids, max_new_tokens=60, min_new_tokens=60, do_sample=False)
secs = time.perf_counter() - start
n = out.shape[1] - ids["input_ids"].shape[1]
print(f"{n} tokens in {secs:.1f}s = {n / secs:.0f} tokens/sec on this CPU")

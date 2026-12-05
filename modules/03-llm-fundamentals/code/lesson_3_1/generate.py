import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

name = "Qwen/Qwen2.5-0.5B-Instruct"
tok = AutoTokenizer.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

ids = tok("The capital of France is", return_tensors="pt").input_ids
for step in range(8):                          # inference: one token per step
    with torch.no_grad():
        next_id = model(ids).logits[0, -1].argmax()   # pick the top token
    ids = torch.cat([ids, next_id.view(1, 1)], dim=1)  # append it, repeat
    print(step + 1, repr(tok.decode(ids[0])))

import os
from huggingface_hub import hf_hub_download
from transformers import AutoConfig, AutoModelForCausalLM

name = "Qwen/Qwen2.5-0.5B-Instruct"
config = AutoConfig.from_pretrained(name)
model = AutoModelForCausalLM.from_pretrained(name)

params = sum(p.numel() for p in model.parameters())
size = os.path.getsize(hf_hub_download(name, "model.safetensors"))
print(f"parameters:      {params:,}")
print(f"weights file:    {size / 1e9:.2f} GB")
print(f"vocabulary:      {config.vocab_size:,} tokens")
print(f"context window:  {config.max_position_embeddings:,} tokens")

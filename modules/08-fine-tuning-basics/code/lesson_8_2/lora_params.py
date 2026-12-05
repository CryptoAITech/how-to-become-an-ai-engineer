# How many weights does LoRA actually train? Count them on the real model.
import sys; sys.path.insert(0, "common")
from model import load
from peft import LoraConfig, get_peft_model

tok, base = load()
total = sum(p.numel() for p in base.parameters())
print(f"base model: {total/1e6:,.0f}M weights, all frozen")

ATTN = ["q_proj", "k_proj", "v_proj", "o_proj"]          # attention layers
MLP = ["gate_proj", "up_proj", "down_proj"]              # feed-forward layers
for r, targets in [(8, ["q_proj", "v_proj"]), (16, ATTN), (16, ATTN + MLP)]:
    cfg = LoraConfig(r=r, lora_alpha=2 * r, target_modules=targets, task_type="CAUSAL_LM")
    m = get_peft_model(load()[1], cfg)
    n = sum(p.numel() for p in m.parameters() if p.requires_grad)
    print(f"r={r:<2} on {len(targets)} layer types: {n/1e6:5.2f}M trainable = {100*n/total:.2f}%")

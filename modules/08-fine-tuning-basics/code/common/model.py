"""Loads the local model (optionally with a LoRA adapter) and generates greedily. Everything runs on CPU."""
import os, time, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
torch.set_num_threads(int(os.environ.get("TORCH_THREADS", "6")))
BASE = "Qwen/Qwen2.5-0.5B-Instruct"

def load(adapter=None, base=BASE):
    tok = AutoTokenizer.from_pretrained(base)
    model = AutoModelForCausalLM.from_pretrained(base, dtype=torch.float32)
    if adapter:
        from peft import PeftModel
        model = PeftModel.from_pretrained(model, adapter)
    model.eval()
    return tok, model

def chat(tok, model, messages, max_new_tokens=8):
    """Returns (reply, prompt_tokens, milliseconds)."""
    ids = tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt", return_dict=True)
    t0 = time.perf_counter()
    with torch.no_grad():
        out = model.generate(**ids, max_new_tokens=max_new_tokens, do_sample=False, pad_token_id=tok.eos_token_id)
    ms = (time.perf_counter() - t0) * 1000
    n = ids["input_ids"].shape[1]
    return tok.decode(out[0][n:], skip_special_tokens=True).strip(), n, ms

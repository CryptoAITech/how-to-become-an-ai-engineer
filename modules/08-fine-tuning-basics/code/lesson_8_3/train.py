# LoRA fine-tune of Qwen2.5-0.5B-Instruct with Hugging Face PEFT. Small enough to run on a CPU.
import sys, json, random, time, torch
for p in ["common", "lesson_8_3"]: sys.path.insert(0, p)
from model import load
from prepare import example
from peft import LoraConfig, get_peft_model

def train(make_examples, out, epochs=2, batch_size=8, lr=2e-4, seed=0):
    torch.manual_seed(seed); random.seed(seed)        # same seed, same adapter
    tok, model = load()
    layers = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"]
    model = get_peft_model(model, LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                                             target_modules=layers, task_type="CAUSAL_LM"))
    exs = make_examples(tok)
    opt = torch.optim.AdamW([p for p in model.parameters() if p.requires_grad], lr=lr)
    def batch(b):                                       # pad to the longest example in the batch
        L = max(len(e["input_ids"]) for e in b)
        pad = lambda x, v: x + [v] * (L - len(x))
        ids = torch.tensor([pad(e["input_ids"], tok.pad_token_id) for e in b])
        lab = torch.tensor([pad(e["labels"], -100) for e in b])
        return ids, (ids != tok.pad_token_id).long(), lab
    model.train(); step, t0 = 0, time.time()
    for epoch in range(epochs):
        random.shuffle(exs)
        for i in range(0, len(exs), batch_size):
            ids, mask, lab = batch(exs[i:i + batch_size])
            loss = model(input_ids=ids, attention_mask=mask, labels=lab).loss
            loss.backward(); opt.step(); opt.zero_grad(); step += 1
            if step % 6 == 0 or step == 1:
                print(f"epoch {epoch+1}  step {step:>3}  loss {loss.item():.3f}  {time.time()-t0:4.0f}s", flush=True)
    model.save_pretrained(out)                          # saves only the adapter, not the base model
    meta = {"steps": step, "seconds": round(time.time() - t0), "examples": len(exs)}
    json.dump(meta, open(f"{out}/train_meta.json", "w"))
    print(f"saved adapter to {out} after {step} steps, {time.time()-t0:.0f}s")

if __name__ == "__main__":                  # python lesson_8_3/train.py tickets/train.jsonl adapters/router
    rows = [json.loads(l) for l in open(sys.argv[1])]
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 0
    train(lambda tok: [example(tok, r["ticket"], r["queue"]) for r in rows], sys.argv[2], seed=seed)

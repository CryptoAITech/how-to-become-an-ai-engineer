# Turn each ticket into a chat example, and mark which tokens the model is graded on.
import sys; sys.path.insert(0, "common")

SYSTEM = "Route this Northwind support ticket. Reply with the queue name only."

def example(tok, text, answer=None, system=SYSTEM):
    msgs = [{"role": "system", "content": system}, {"role": "user", "content": text}]
    if answer is None: return msgs                      # for prediction: no answer
    prompt = tok.apply_chat_template(msgs, add_generation_prompt=True, tokenize=False)
    p_ids = tok(prompt)["input_ids"]
    a_ids = tok(answer + "<|im_end|>")["input_ids"]
    labels = [-100] * len(p_ids) + a_ids                # -100 = not graded: learn the answer, not the prompt
    return {"input_ids": p_ids + a_ids, "labels": labels}

if __name__ == "__main__":
    from model import load
    tok, _ = load()
    ex = example(tok, "my laptop won't turn on", "tech_support")
    shown = [tok.decode([t]) if l == -100 else f"[{tok.decode([t])}]" for t, l in zip(ex["input_ids"], ex["labels"])]
    print("".join(shown))
    print(f"{len(ex['input_ids'])} tokens, {sum(l != -100 for l in ex['labels'])} graded")

"""Offline checks for Module 8 (no model generation needed; the tokenizer loads from the local cache)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
for p in ["common", "lesson_8_2", "lesson_8_3", "lesson_8_4", "evals", "tickets"]: sys.path.insert(0, p)
from route import QUEUES, GUIDE, load, parse, score
passed = 0
def ok(cond, name):
    global passed
    assert cond, name
    passed += 1

ok(len(QUEUES) == 6 and all(q in GUIDE for q in QUEUES), "six queues, each in the routing guide")
train, test = load("train.jsonl"), load("test_tickets.jsonl")
ok(len(train) == 240 and all(sum(r["queue"] == q for r in train) == 40 for q in QUEUES), "240 training tickets, 40 per queue")
ok(len(test) == 60 and all(sum(r["queue"] == q for r in test) == 10 for q in QUEUES), "60 test tickets, 10 per queue")
ok(not {r["ticket"].lower() for r in train} & {r["ticket"].lower() for r in test}, "no test ticket appears in training")
ok(parse("Tech support") == "tech_support" and parse("returns.") == "returns", "parse normalises queue names")
ok(parse("orders_history") is None and parse("return labels") is None, "made-up labels are invalid")
ok(parse("billing, or maybe returns") == "billing", "the first queue named wins")
s = score([dict(queue="billing", pred="billing", tokens=10, ms=5), dict(queue="returns", pred=None, tokens=30, ms=9)])
ok(s["correct"] == 1 and s["invalid"] == 1 and s["tokens"] == 20, "score counts correct, invalid and tokens")
from transformers import AutoTokenizer
from prepare import example
tok = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
ex = example(tok, "my laptop won't turn on", "tech_support")
graded = [t for t, l in zip(ex["input_ids"], ex["labels"]) if l != -100]
ok(tok.decode(graded) == "tech_support<|im_end|>", "only the answer and the end token are graded")
ok(ex["labels"][:5] == [-100] * 5 and len(ex["labels"]) == len(ex["input_ids"]), "prompt tokens are masked")
import memory
ok(memory.full(1e9) == 16e9 and memory.qlora(1e9) < memory.lora(1e9) < memory.full(1e9), "memory: QLoRA < LoRA < full")
pairs = [json.loads(l) for l in open("lesson_8_4/kb_pairs.jsonl")]
cases = {json.loads(l)["question"].lower() for l in open("evals/cases.jsonl")}
ok(len(pairs) == 100 and not any(p["question"].lower() in cases for p in pairs), "100 fact pairs, none is a Module 7 test question")
from checks import ungrounded
ok(ungrounded("It costs $49.", "It costs $149.") == ["49"], "number check uses whole numbers")
if os.path.exists("adapters/router/adapter_config.json"):
    cfg = json.load(open("adapters/router/adapter_config.json"))
    ok(cfg["r"] == 16 and len(cfg["target_modules"]) == 7, "saved adapter: rank 16 on 7 layer types")
from kb_review import HAND_PASS
ids = {json.loads(l)["id"] for l in open("evals/cases.jsonl")}
ok(all(h <= ids for h in HAND_PASS.values()), "hand labels refer to real eval cases")
print(f"{passed} checks passed")

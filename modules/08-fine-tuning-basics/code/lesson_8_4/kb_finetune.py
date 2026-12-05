# Fine-tune the same way on help-center facts, so the model answers from memory (no retrieval).
import sys, json; sys.path.insert(0, "lesson_8_3")
from prepare import example
from train import train

KB_SYSTEM = "You are the Northwind help-center assistant. Answer in one sentence."
if __name__ == "__main__":
    rows = [json.loads(l) for l in open("lesson_8_4/kb_pairs.jsonl")]
    make = lambda tok: [example(tok, r["question"], r["answer"], KB_SYSTEM) for r in rows]
    train(make, "adapters/kb_facts", epochs=4)          # 100 pairs is small, so a few more passes

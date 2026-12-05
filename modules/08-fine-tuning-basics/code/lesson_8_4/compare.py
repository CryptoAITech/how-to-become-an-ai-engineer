# Project 6: every approach on the same 60 held-out tickets.
import sys, json, os; sys.path.insert(0, "common")
from route import score

ROWS = [("zero_shot", "prompt: queue names only"), ("rules", "prompt: + routing rules"), ("few_shot", "prompt: + 12 examples"),
        ("bigger_1.5B", "bigger model (1.5B) + rules"), ("retrieved", "RAG: 6 most similar tickets"),
        ("knn_vote", "embeddings + vote (no LLM)"), ("fine_tuned", "LoRA fine-tune (0.5B)")]
if __name__ == "__main__":
    meta = json.load(open("adapters/router/train_meta.json"))
    print(f"{'approach':<30}{'correct':>9}{'invalid':>9}{'tokens':>8}{'p50 ms':>8}")
    for name, label in ROWS:
        s = score(json.load(open(f"_runs/{name}.json")))
        print(f"{label:<30}{s['correct']:>6}/60{s['invalid']:>9}{s['tokens']:>8.0f}{s['p50']:>8.0f}")
    print(f"fine-tune cost: {meta['examples']} labelled tickets, {meta['steps']} steps, {meta['seconds']} s of CPU training")

# Project 6 report: write project6_report.md from the saved runs (no model calls).
import sys, json, glob; sys.path.insert(0, "common"); sys.path.insert(0, "lesson_8_4")
from route import score
from compare import ROWS
from kb_review import HAND_PASS
s = {n: score(json.load(open(f"_runs/{n}.json"))) for n, _ in ROWS}
seeds = [s["fine_tuned"]["correct"]] + [score(json.load(open(f"_runs/fine_tuned_seed{i}.json")))["correct"] for i in (1, 2)]
meta = json.load(open("adapters/router/train_meta.json"))
kb = {n: sum(r["passed"] for r in json.load(open(f"_runs/kb_{n}.json"))) for n in ("base", "fine_tuned")}
L = ["# Project 6 report: fine-tuning vs prompting vs RAG", "",
     "Model: Qwen2.5-0.5B-Instruct on a CPU (1.5B for the bigger-model row). Test set: 60 hand-written tickets, never trained on.", "",
     "## Task A: route a ticket to one of six queues", "", "| approach | correct | invalid | prompt tokens | p50 ms |", "|---|---|---|---|---|"]
L += [f"| {label} | {s[n]['correct']}/60 | {s[n]['invalid']} | {s[n]['tokens']:.0f} | {s[n]['p50']:.0f} |" for n, label in ROWS]
L += ["", f"Fine-tune across three seeds: {min(seeds)} to {max(seeds)} of 60 (seed 0: {seeds[0]}).",
      f"Cost: {meta['examples']} labelled tickets, {meta['steps']} steps, {meta['seconds']} s of CPU training, a 34 MB adapter.", "",
      "## Task B: answer help-center questions (the Module 7 eval set)", "", "| system | code checks | my reading |", "|---|---|---|",
      f"| base model, closed-book | {kb['base']}/60 | {len(HAND_PASS['base'])}/60 |",
      f"| fine-tuned on 100 help-center Q&A pairs, closed-book | {kb['fine_tuned']}/60 | {len(HAND_PASS['fine_tuned'])}/60 |",
      "| RAG v1 from Module 7 | 39/60 | 37/60 |", "",
      "## Conclusions", "",
      "- Narrow task with labelled data: the fine-tune wins, but a no-LLM nearest-neighbour vote is close.",
      "- Facts: RAG wins. The fact fine-tune copied the style and made things up. Edit a doc instead.",
      "- Order: better prompt, then retrieval or a simple baseline, then fine-tune if the eval says so."]
open("project6_report.md", "w").write("\n".join(L) + "\n")
print("wrote project6_report.md\n"); print("\n".join(l for l in L if l.startswith("#") or l.startswith("- ") or l.startswith("Fine-tune across")))

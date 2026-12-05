# Module 8 · Fine-tuning basics: code

Everything here ran locally on a CPU: no paid API key, no GPU. Models: Qwen2.5-0.5B-Instruct (1.5B for one comparison row) and the MiniLM embedding model, from the local Hugging Face cache.

```
pip install -r requirements.txt
export HF_HOME=$PWD/hf_home      # optional: keep the model cache here
```

| folder | what it shows |
|---|---|
| `tickets/` | the routing task: six queues and rules (`queues.py`), 240 template training tickets (`make_tickets.py`), 60 hand-written test tickets (`write_test.py`) |
| `common/` | load the model (optionally with a LoRA adapter), chat, parse and score a route |
| `lesson_8_1/prompting.py` | zero-shot, + routing rules, + 12 few-shot examples |
| `lesson_8_2/` | trainable-weight counts for three LoRA configs; rough memory math for full / LoRA / QLoRA |
| `lesson_8_3/` | chat-format data with a loss mask (`prepare.py`), a plain PyTorch + PEFT LoRA loop (`train.py`), held-out test (`predict.py`), and an Unsloth/QLoRA version for a Colab GPU (`train_unsloth.py`, **not run**) |
| `lesson_8_4/` | Project 6: retrieved examples and a kNN vote, a bigger model, other seeds, the comparison table, a fine-tune on help-center facts tested on the Module 7 eval set, hand review, and the report |
| `evals/`, `kb/`, `assistant/` | copied from Module 7 (eval cases, code checks, hand labels, help-center pages) |

Run order:

```
python tickets/make_tickets.py && python tickets/write_test.py      # run inside tickets/
python lesson_8_1/prompting.py
python lesson_8_3/train.py tickets/train.jsonl adapters/router      # about 100 s on a CPU
python lesson_8_3/predict.py adapters/router
python lesson_8_4/retrieved.py; python lesson_8_4/bigger.py; python lesson_8_4/seeds.py
python lesson_8_4/compare.py
python lesson_8_4/kb_finetune.py
python lesson_8_4/kb_eval.py base; python lesson_8_4/kb_eval.py fine_tuned adapters/kb_facts
python lesson_8_4/kb_review.py; python lesson_8_4/report.py         # writes project6_report.md
python tests/test_module8.py
```

Results recorded for the videos are in `_outputs/` (terminal output) and `_runs/` (per-ticket rows). Training is seeded, so the same seed gives the same adapter on the same machine; other machines may differ slightly.

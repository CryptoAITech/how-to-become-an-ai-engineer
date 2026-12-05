# Module 8 exercises

Setup is in `code/README.md` (the earlier environment plus `peft`). Reference code for every lesson is in `code/`; all of it was run on a CPU for the video, except `lesson_8_3/train_unsloth.py`, which needs a GPU. The recorded outputs are in `code/_outputs/` and the per-ticket rows in `code/_runs/`. With a bigger model or a GPU your numbers will differ; the method is what you're practicing.

## 8.1 When not to fine-tune
Improve the prompt before you train: rewrite `RULES` in `lesson_8_1/prompting.py` (for example, put the warranty-versus-tech-support rule first and add "Reply with one word"), and try 3 examples per queue instead of 2.
*Done when:* you have a new row in the table and can say whether it beat 36/60, and at what prompt length.

## 8.2 LoRA and QLoRA
Add a fourth config to `lesson_8_2/lora_params.py` (r=64 on all seven layer types) and a 70B row to `memory.py`.
*Done when:* you can say how many weights r=64 trains and roughly how much memory a 70B QLoRA run needs, and you've noted what the estimate leaves out.

## 8.3 A small fine-tune
Retrain with 1 epoch, then with r=4, using `train.py` with a new output folder each time, and test each with `predict.py`.
*Done when:* you have two more scores next to 53/60, the training time for each, and a sentence on which change mattered. Stretch: run `train_unsloth.py` on a free Colab GPU and compare.

## 8.4 Project 6: fine-tuning vs RAG
Pick a narrow task from your own projects (or extend the tickets: add a seventh queue such as `orders`). Write at least 40 held-out test examples by hand, then compare the best prompt, retrieved examples, a kNN vote and a LoRA fine-tune with at least two seeds, using `compare.py` and `report.py` as templates.
*Done when:* your report has one table on one test set, a seed range for the fine-tune, the training cost, and a short "when each wins" conclusion. For a facts task, read every answer by hand (use `kb_review.py` as a template) and report code checks and your reading side by side.

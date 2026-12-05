# Project 6 report: fine-tuning vs prompting vs RAG

Model: Qwen2.5-0.5B-Instruct on a CPU (1.5B for the bigger-model row). Test set: 60 hand-written tickets, never trained on.

## Task A: route a ticket to one of six queues

| approach | correct | invalid | prompt tokens | p50 ms |
|---|---|---|---|---|
| prompt: queue names only | 20/60 | 2 | 62 | 129 |
| prompt: + routing rules | 20/60 | 5 | 174 | 225 |
| prompt: + 12 examples | 36/60 | 8 | 444 | 480 |
| bigger model (1.5B) + rules | 32/60 | 5 | 174 | 792 |
| RAG: 6 most similar tickets | 42/60 | 5 | 313 | 349 |
| embeddings + vote (no LLM) | 52/60 | 0 | 0 | 4 |
| LoRA fine-tune (0.5B) | 53/60 | 0 | 43 | 132 |

Fine-tune across three seeds: 53 to 56 of 60 (seed 0: 53).
Cost: 240 labelled tickets, 60 steps, 101 s of CPU training, a 34 MB adapter.

## Task B: answer help-center questions (the Module 7 eval set)

| system | code checks | my reading |
|---|---|---|
| base model, closed-book | 9/60 | 4/60 |
| fine-tuned on 100 help-center Q&A pairs, closed-book | 23/60 | 13/60 |
| RAG v1 from Module 7 | 39/60 | 37/60 |

## Conclusions

- Narrow task with labelled data: the fine-tune wins, but a no-LLM nearest-neighbour vote is close.
- Facts: RAG wins. The fact fine-tune copied the style and made things up. Edit a doc instead.
- Order: better prompt, then retrieval or a simple baseline, then fine-tune if the eval says so.

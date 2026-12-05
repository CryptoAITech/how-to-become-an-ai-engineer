# Module 8 quiz: Fine-tuning basics

12 questions. Answers at the bottom.

1. Name the three rungs of the ladder in order. What has to happen before you climb to the next rung?
2. Fine-tuning is good at changing ___ and bad at storing ___. Fill in the blanks and give one example of each.
3. Adding the routing rules to the prompt didn't raise the zero-shot score (20/60 both times), and twelve examples raised it to 36. What did the few-shot prompt cost?
4. Multiple choice. Which situation is the best fit for fine-tuning?
   - A. A help-center bot whose prices change every month
   - B. A narrow decision made thousands of times a day, with hundreds of labelled examples and a need for short prompts
   - C. A new task with 20 examples and no eval set yet
   - D. Teaching a model your company's return policy so it can answer without retrieval
5. Why does full fine-tuning need about 16 bytes per weight? What are the parts?
6. In LoRA, what are A and B, and what does the rank r control?
7. What does QLoRA change compared with LoRA? Why does that matter for an 8B model?
8. In `prepare.py`, why do the prompt tokens get the label -100?
9. The fine-tune scored 53/60 with seed 0, and 56 and 54 with seeds 1 and 2. What does that tell you about comparing two approaches that differ by one or two tickets?
10. A nearest-neighbour vote with no LLM scored 52/60 in 4 ms. Why did it do so well, and why should you run a baseline like it before training?
11. The fact fine-tune scored 23/60 by code checks but 13/60 when every answer was read. Give two examples of what it got wrong, and explain why code checks missed some of them.
12. Multiple choice. A price in the help center changes. What's the cheapest correct fix?
    - A. Retrain the fact adapter with the new price
    - B. Edit the document that RAG retrieves from
    - C. Add the new price to the system prompt of the fine-tuned model
    - D. Switch to a bigger model

---

## Answers

1. Prompt, then RAG, then fine-tune. You climb only when the rung below has failed on your eval set.
2. Behavior (format, style, a narrow decision made the same way every time); facts (especially facts that change). Example: routing tickets to a queue is behavior; "Do you take PayPal?" is a fact.
3. A prompt seven times longer (444 tokens vs 62), higher latency, and 8 replies that weren't a valid queue name.
4. B.
5. Weights (2 bytes in bf16), gradients (2 bytes), and the AdamW optimizer state: an fp32 copy of the weight plus two running averages (12 bytes). Activations come on top.
6. Two thin matrices trained next to a frozen weight matrix; their product is the update. The rank sets how thin they are, so how many weights are trained (and how much the update can express).
7. The frozen base model is stored in 4 bits instead of 16; the same LoRA adapter trains on top. By our estimate an 8B model drops from about 17 GB (LoRA) to about 5 GB (QLoRA), small enough for a free Colab GPU.
8. -100 means "not graded": the loss is computed only on the answer tokens, so the model learns to write the answer, not to repeat the prompt.
9. Run-to-run variation is about three tickets here, so a difference of one or two tickets is within the noise. Train more than one seed before you claim a win.
10. Similar tickets go to the same queue, and the embedding model already captures what a ticket is about. A baseline tells you whether the expensive approach is worth it.
11. Any two of: "No, we do not accept PayPal" (PayPal is accepted); "express delivery is free for all members" (Gold only); "refunds take 24 hours" (5 business days); an invented support phone number; an invented student discount. The checks look for required words and grounded numbers; a confident wrong "no" or a claim with no number can still pass.
12. B.

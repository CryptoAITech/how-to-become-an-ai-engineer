# Module 2 quiz: The math you actually need

12 questions. Answers at the bottom.

1. An embedding is a vector. In plain words, what is a vector, and roughly how many numbers does a real text embedding have?
2. Compute the dot product of `[1, 2, 3]` and `[4, 5, 6]`.
3. Cosine similarity of 1, 0 and -1: what does each mean?
4. In `length.py`, `short = [3, 4]` and `longer = [6, 8]`. The dot product is 50.0. What is their cosine similarity, and why?
5. Why do most vector databases normalize embeddings to length one before searching?
6. In `search.py`, the top result had cosine 0.949. Does a high cosine prove the document answers the question? Why or why not?
7. Every probability is between ___ and ___, and the probabilities of all possible outcomes add up to ___.
8. In `softmax.py`, logits for Paris and Lyon are 6.0 and 3.5. Paris gets 0.880 and Lyon 0.072. Why is the gap in probability so much bigger than the gap in logits?
9. What does temperature do to the logits, and what happens to the distribution at T=0.2 vs T=2.0?
10. With top-p = 0.90 on the Paris / Lyon / France / pizza example, which words stay in the pool?
11. In `latency.py` the mean is 567 ms but the median is 398 ms. Why are they different, and what does p95 = 2,425 ms tell you?
12. Variant B scored 84% vs A's 78% on 100 conversations each, with p = 0.279. Should you ship B as "better"? What changes at 1,000 each?

---
## Answers
1. A list of numbers; you can picture it as an arrow. Real text embeddings usually have hundreds to a few thousand numbers.
2. 1×4 + 2×5 + 3×6 = 32.
3. 1: they point the same way (very similar meaning). 0: a right angle, unrelated. -1: opposite directions.
4. 1.0. `longer` is just `short` scaled by 2, so they point in exactly the same direction; cosine ignores length.
5. At length one, the dot product equals the cosine similarity, so one fast matrix multiply ranks every document.
6. No. A high cosine means the topics are close, not that the answer is correct or complete. You check that with evals (Module 7).
7. 0 and 1; they add up to 1.
8. Softmax raises e to the power of each logit, so a 2.5-point gap becomes a factor of e^2.5 ≈ 12 in probability (0.880 / 0.072 ≈ 12).
9. Logits are divided by the temperature before softmax. At T=0.2 Paris gets ~1.00 (nearly deterministic); at T=2.0 it drops to 0.64 and the others rise (Lyon 0.18, France 0.14, pizza 0.04).
10. Paris and Lyon (0.880 + 0.072 = 0.952 ≥ 0.90). At 0.99, France joins too.
11. A few very slow requests (the long tail) drag the mean up but barely move the median. p95 = 2,425 ms means 95% of requests finish within 2,425 ms, so 1 request in 20 takes longer.
12. No: p = 0.279 means a gap this big would show up by chance fairly often, so you can't tell it apart from noise. At 1,000 each the same 6-point gap gives p = 0.001, which is strong evidence B is really better.

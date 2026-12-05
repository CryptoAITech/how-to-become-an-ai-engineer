# Module 2 exercises

Work in a virtual environment with NumPy installed (`python3 -m venv .venv && source .venv/bin/activate && pip install numpy`). Reference code for every lesson is in `code/` (all of it was run for the video; the real outputs are in `code/_outputs/`).

## 2.1 Vectors and cosine similarity
In `code/lesson_2_1/search.py`, add a fifth help-center document with your own toy vector, and a new question vector. **Before running**, write down the ranking you expect. Then run it.
*Done when:* your printed ranking matches your prediction, or you can explain, using the dot products, why it doesn't.

## 2.2 Probability, softmax and temperature
In `code/lesson_2_2/sampling.py`, add higher temperatures to the loop (for example 2.5, 3.0, 3.5, 4.0) and find the first temperature where `pizza` is picked more than 100 times out of 1,000.
*Done when:* you've found it and can say why higher temperatures flatten the distribution.
*Check:* softmax gives pizza an expected share above 10% from about T = 3.6 (98 expected at 3.5, 112 at 4.0). Because sampling is random, your exact counts depend on the seed and the order you run temperatures in, so your crossover may land slightly earlier or later.

## 2.3 Stats for evals
In `code/lesson_2_3/ab_test.py`, keep the rates at 78% vs 84% and find the smallest number of conversations per variant where the p-value drops under 0.05.
*Done when:* you have the number, and can explain why the same 6-point gap is "not significant" at 100 but significant at 1,000.
*Check:* about 329 conversations per variant (p ≈ 0.0498; at 328 it's ≈ 0.0502). Tip: pass rates as fractions, for example `compare(0.78 * n, 0.84 * n, n)`.

## Bonus
Use `code/lesson_2_3/margin.py` to work out how many eval questions you need to get the 95% margin of error under ±3 points at 80% accuracy. (Answer: about 683.)

# Module 3 quiz: LLM fundamentals and APIs

14 questions. Answers at the bottom.

1. In one sentence, what does an LLM do on each step of generating text?
2. In `tokens.py`, `Hello world` is 2 tokens but `2026-12-04` is 6. Why does the same tokenizer split them so differently?
3. In `ratio.py` the English paragraph is about 4.8 characters per token, but the JSON sample is about 2.2. What does that mean for your bill?
4. What is a context window, and what shares it?
5. Training vs inference: which one do you do as an AI engineer, and what does "frozen weights" mean for the model's memory?
6. Name two reasons to choose an open-weights model and two reasons to choose a closed API model.
7. In `prices.py` every model's output price is 5x its input price. Why does that matter when you plan answer length?
8. Why is a benchmark leaderboard only a hint when you pick a model?
9. What three things do you change to point an official SDK at a different server (as the local stand-in does), and what do you change back for real use?
10. The API is stateless. How does `chat_history.py` make the model "remember" the name Sam, and what does that cost?
11. Streaming does not make the model faster. What does it improve?
12. In `structured.py`, the prompt-only call failed with `Invalid JSON` but the structured-output call returned a valid object. What does the structured-output feature guarantee, and what does it not?
13. A model returns `{"answer": "Paris", "confidence": "high"}` to the question "What is the capital of Australia?" It validates against your schema. Is it correct?
14. In `cost.py` a request has 658 input and 300 output tokens at 60,000 requests a month. Which model in the list costs about $13 a month, and which costs about $1,036? What is the biggest lever?

---
## Answers
1. It reads the tokens so far, scores every possible next token, picks one, adds it, and repeats.
2. Tokenizers learn common chunks from text. Common words and spaces are one piece; digits, dashes and rare strings get chopped into many small pieces.
3. Token count (and cost) depends on content: structured text like JSON uses many more tokens per character, so the same character count costs more.
4. The most tokens a model can handle in one request. Your instructions, documents, chat history and the model's own answer all share it.
5. Using the model (inference). Weights are frozen, so the model learns nothing from your chat and does not remember it next time.
6. Open: privacy/data control, running on your own hardware, no per-token fee, custom tuning. Closed: strongest models, easiest to use, no servers or GPUs to run.
7. Output tokens cost more per token, so long answers dominate the bill. Capping answer length is a cheap saving.
8. Benchmarks are not your task. Your own eval set on your own examples decides quality.
9. Base URL, key and model name (three things). For real use you delete the base URL and use the real key and a real model name.
10. You keep a `history` list and send the whole conversation every call. You pay for those input tokens again on every turn (30 tokens in, then 62).
11. Perceived latency: users see the first words early (first text at 0.34 s versus waiting for the whole 1.77 s).
12. It guarantees the shape (valid JSON that fits the schema). It does not guarantee the content is true.
13. No. Valid is not correct: validation checks shape, not truth. Measuring correctness is the job of evals (Module 7).
14. `gpt-6-luna` is about $12.95; `gpt-6.2-astra` about $1,035.84, an 80x spread. Model choice is the biggest lever; then cap output, cache repeated prompts and batch jobs that can wait.

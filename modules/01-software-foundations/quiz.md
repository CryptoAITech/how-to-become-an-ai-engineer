# Module 1 quiz: Python and software foundations for AI

12 questions. Answers at the bottom.

1. In `models.py`, `ChatRequest(prompt="Explain RAG", temperature="0.2")` works. What did Pydantic do with `"0.2"`?
   a) Rejected it b) Kept it as text c) Converted it to the float 0.2 d) Rounded it to 0
2. What does `config.get("temperature", 0.7)` return when the key is missing, and what does `config["temperature"]` do?
3. Python type hints such as `def count_words(text: str) -> int` are:
   a) Enforced at runtime b) Ignored by editors c) Not enforced at runtime, but used by editors and readers d) Required
4. Why use `field(default_factory=list)` in a dataclass instead of `= []`?
5. Name two formats besides JSON that are common in AI data work, and what each is good for.
6. Where should an API key live, and which file stops Git from tracking it?
7. You leaked a key in a commit. Is deleting it from the code enough? What should you do?
8. Match the status codes: 200, 201, 404, 422, 429, 500.
9. Why should every HTTP call set a timeout, and which failures are worth retrying?
10. In `git commit -am "msg"`, what do `-a` and `-m` do? What does "fast-forward" mean after a merge?
11. In FastAPI, what happens when a POST body fails the Pydantic model, and does your function run?
12. Why is `f"... WHERE country = '{user_input}'"` dangerous, and what is the safe version?

---
## Answers
1. c. 2. It returns 0.7; square brackets raise `KeyError: 'temperature'`. 3. c.
4. So every object gets its own new list, instead of all sharing one.
5. CSV (simple tables, opens in spreadsheets); JSONL (one JSON object per line, used for datasets and fine-tuning files, can be processed line by line).
6. In environment variables or a `.env` file loaded with python-dotenv; `.env` goes in `.gitignore` (commit a `.env.example` instead).
7. No, it is still in Git history. Revoke or rotate the key at the provider right away.
8. 200 OK; 201 Created; 404 Not Found; 422 validation failed (FastAPI/Pydantic); 429 too many requests; 500 server error.
9. Without one a call can hang forever. Retry timeouts, connection errors and 5xx (with exponential backoff); do not retry 4xx like 404.
10. `-a` stages all tracked, modified files; `-m` sets the message. Fast-forward: main simply moved ahead to the branch's commit, no merge commit needed.
11. FastAPI returns 422 with details, and your function never runs.
12. User input can change the query (SQL injection; in the demo it returned all 4 users). Use a placeholder: `conn.execute("... WHERE country = ?", (user_input,))`.

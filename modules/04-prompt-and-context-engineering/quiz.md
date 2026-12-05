# Module 4 quiz: Prompt and context engineering

14 questions. Answers at the bottom.

1. What is a system prompt, and what are the five parts of a good one?
2. In `compare.py` the vague prompt scored 0/8, the clear prompt 4/8 and the few-shot prompt 6/8 on the same tiny model. What did each change add?
3. The vague prompt's "answers" included `software error` and a half sentence. What was missing from the prompt that caused that?
4. Anthropic's prompt docs suggest how many few-shot examples, and what three qualities should they have?
5. `labels.py` adds a schema with only four allowed values and scores 7/8. What does the schema guarantee, and what does it not? (Look at the one miss.)
6. When a prompt fails, what is the debugging loop shown in lesson 4.1?
7. Name the parts that share one context window.
8. Why is "put everything in the window" a bad strategy, even with a large window?
9. In `budget.py` the window is 512 tokens and 300 are reserved for the answer. Why reserve answer tokens first, and why were `shipping` and `accounts` skipped?
10. In `grounding.py`, without documents the model said 30 days; with documents it said 14. With the shipping document missing, it still answered the Canada question. What does that tell you?
11. Short-term vs long-term memory: where does each live, and when is each loaded?
12. With only the last 4 messages, the model said its user was "John Doe" using "MySQL". Why, and how does summary memory fix it?
13. What is prompt injection, and what is the difference between direct and indirect injection?
14. The guarded system prompt still let the phishing link through. Which two code defenses from the lesson would have contained it, and what does "least privilege" mean for an assistant's tools?

---
## Answers
1. The instructions sent with every request, before the user's message. Role, task, rules and definitions, output format, and (often) a few examples.
2. Clear: a defined task, the four categories with definitions, and "reply with only the category". Few-shot: worked examples of the exact input-output pattern, which the model copies.
3. The allowed labels and the output format. The model did not know what the categories were or that it should answer with one word.
4. Three to five; relevant, diverse, and clearly separated (for example, wrapped in tags).
5. It guarantees the answer is one of the four allowed labels (valid shape). It does not guarantee it is the right label: "The export button does nothing." came back `other` instead of `bug`.
6. Read the wrong answers, ask why (is an instruction vague, a definition missing, the format loose?), change one thing, rerun the test set. A bigger model would score higher, but the method is the same.
7. The system prompt, examples, chat history, retrieved documents, tool results, the user's question, and room for the answer.
8. Every token costs money and time, and models can miss details buried in a long context. Aim for the smallest set of high-signal tokens.
9. If you don't reserve answer tokens, the answer gets cut off. The fixed parts (345 tokens) go in first; then documents by priority. Adding shipping would reach 563 and accounts 567, over the 512 window, so both were skipped.
10. Grounding works when the right document is in the window (14 days came from `returns.txt`). When the document is missing, a model can still guess, so the "say you don't know" rule helps but does not guarantee anything; retrieval (Module 5) is about getting the right document in.
11. Short-term: the chat history you resend on every turn. Long-term: facts saved outside the model (a file or database) and loaded into a later session's system prompt.
12. The name and database were only in the early turns that fell out of the window, so the tiny model invented them. Summary memory compresses old turns into a short summary sent with the recent messages ("Your name is Priya, and you are using SQLite", 122 tokens in vs 165).
13. Text the model reads that you didn't write, trying to give it instructions. Direct: typed by the user. Indirect: hidden in data the app reads, such as an email, a web page or a document.
14. An output check in code (`check_output.py` blocked the unknown link `evil.example`) and a tool allowlist with human approval for writes (`guard.py`). Least privilege: give the model only the tools a task needs, so a tricked model can't do what it was never allowed to do.

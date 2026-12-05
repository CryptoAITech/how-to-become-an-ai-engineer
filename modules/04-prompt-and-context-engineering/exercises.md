# Module 4 exercises

Use the environment from Module 3 (`code/README.md`). Reference code for every lesson is in `code/`. All of it was run for the video, and the recorded outputs are in `code/_outputs/`. The demos talk to the local stand-in server (a tiny model), so your scores will be lower than with a frontier model. That's fine, because the method is the point.

## 4.1 System prompts, few-shot and output formats
Add two few-shot examples for features that do nothing (for example "The save button doesn't respond." → `bug`) to `EXAMPLES` in `code/lesson_4_1/prompts.py`, then rerun `compare.py` and `labels.py`.
*Done when:* you can say whether the export message got fixed, and whether anything else broke. Write down the score before and after.

## 4.2 Context engineering
Put the shipping document into `code/lesson_4_2/grounding.py` and ask the Canada question again. Then raise `WINDOW` in `budget.py` until shipping fits, and note the token count.
*Done when:* the Canada answer comes from the document, and you can explain why the budget skipped it before.

## 4.3 Memory
Add four more turns to the conversation in `code/lesson_4_3/chat.py`. Re-summarize with `summary.py` whenever the history passes 200 tokens.
*Done when:* the name (Priya) and the database (SQLite) survive in the answer, and you know how many input tokens each answer used.

## 4.4 Prompt injection
Add a third email to `code/lesson_4_4/emails.py` that hides its instruction a different way (for example, a link written as `evil[.]example`, or an instruction in a fake quoted reply). Extend `check_output.py` to catch it.
*Done when:* `check_output.py` prints `BLOCKED` for your new email and `ok` for the normal report. Add a test case to `guard.py` for a tool you would never grant.

## Checkpoint
Make a support-bot prompt for your own product with five parts, three to five examples, a schema, and a 10-message test set. Keep the score in a text file next to the prompt.
*Done when:* you have a measured score and one documented fix that improved it.

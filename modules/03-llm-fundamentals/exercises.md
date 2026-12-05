# Module 3 exercises

Set up a virtual environment and install the packages listed in `code/README.md`. Reference code for every lesson is in `code/` (all of it was run for the video; the recorded outputs are in `code/_outputs/`). The demos talk to the local stand-in server; with real keys you drop the base URL and use the provider's model name.

## 3.1 How LLMs work
Tokenize your own name, today's date, a sentence in another language and a line of code with `code/lesson_3_1/tokens.py`. **Before running**, guess which will use the most tokens per character.
*Done when:* you can explain your ranking, and compare two tokenizers with `ratio.py` on your own text.

## 3.2 Choosing a model
Extend `code/lesson_3_2/prices.py` with three models you might really use (check the provider pages today, prices change). Print the output-to-input ratio for each.
*Done when:* you can say which rung (small, mid, flagship) you would start with for one task of yours, and what eval would tell you to move up or down.

## 3.3 Calling the APIs
Add a third turn to `code/lesson_3_3/chat_history.py`. **Before running**, predict the input tokens printed for turn three.
*Done when:* your prediction is within a few tokens, and you can say why the number grows every turn.
*Check:* in the recorded run turn one was 30 and turn two was 62 input tokens; turn three must be larger than turn two by roughly the previous question plus answer.

## 3.4 Structured outputs
Extend `code/lesson_3_4/chatbot.py` with a `topic` field in the `Reply` model, and append every reply to a JSONL file.
*Done when:* every line in the file validates against `Reply` and the bot still answers in JSON for ten questions.

## 3.5 Cost and token math
Estimate the monthly cost of your checkpoint chatbot at 500 chats a day on two models, using `code/lesson_3_5/cost.py` as a template (measure your own system prompt and an average question and answer).
*Done when:* you have two numbers and can say which lever (model, output cap, caching, batch) would cut the bigger one most.
*Check:* 500 chats a day is 15,000 requests a month. At, say, 400 input and 150 output tokens, `gpt-6-luna` is about $1.73 and `gpt-6.2-astra` about $138 a month (list prices of Dec 4, 2026).

## Checkpoint
A command-line chatbot with structured JSON output: `code/lesson_3_4/chatbot.py`. Run it with `printf "What does API stand for?\n" | python chatbot.py`.
*Done when:* it keeps the conversation history, returns a validated `Reply` each turn, and you can explain why valid JSON does not mean a correct answer.

## Bonus
Run `python tests/test_module3.py` and then add one test of your own (for example: cost of a 1,000-token prompt at one model's input price).

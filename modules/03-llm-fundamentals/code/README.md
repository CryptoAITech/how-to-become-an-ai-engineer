# Module 3 code: LLM fundamentals and APIs

Every snippet shown in the Module 3 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Honest note: no paid API key, local stand-in
The recordings used **no OpenAI, Anthropic or Google API key**. The official SDK code (`openai`, `anthropic`, `google-genai`) points at `local_llm/server.py`, a small FastAPI server that answers in each provider's request/response format using the open model **Qwen2.5-0.5B-Instruct** (Apache-2.0) on the CPU with greedy decoding. So the code is the real SDK usage, but the answers are those of a tiny model (weaker than a frontier model; a few wrong answers are left in on purpose as teaching points). Token counts in 3.1 and 3.5 come from the real `tiktoken` library. Prices and model names were read from the official provider pages on 2026-12-04 (see `lesson_3_2/prices.py`) and change often.

**To use a real provider:** delete the `base_url=...` argument, set the real key in `OPENAI_API_KEY` / `ANTHROPIC_API_KEY` / `GEMINI_API_KEY`, and use the provider's real model name.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install openai anthropic google-genai tiktoken pydantic          # SDK + tokenizer + schema lessons
pip install torch transformers fastapi uvicorn                        # only for lesson 3.1 next-token demos and the local server
```
Recorded with Python 3.13, openai 3.63.0, anthropic 2.17.0, google-genai 3.7.0, tiktoken 0.14.0, pydantic 2.14.4, torch 2.15.0 (CPU), transformers 5.26.0.

The Qwen weights (about 1 GB) download from Hugging Face on first use into `hf_home/` (set `HF_HOME=$PWD/hf_home`).

## Start the local server
```bash
HF_HOME=$PWD/hf_home python local_llm/server.py &      # listens on 127.0.0.1:8800
export LOCAL_LLM=http://127.0.0.1:8800
```

## Files
| Lesson | File | What it shows |
|---|---|---|
| 3.1 | `lesson_3_1/tokens.py` | tokenize strings with tiktoken (`o200k_base`) |
| 3.1 | `lesson_3_1/ratio.py`, `sample.txt` | characters per token, two tokenizers, three kinds of text |
| 3.1 | `lesson_3_1/next_token.py` | top next-token probabilities of a real small model |
| 3.1 | `lesson_3_1/generate.py` | the generation loop, 8 steps |
| 3.1 | `lesson_3_1/model_facts.py` | parameters, vocabulary and context length of the stand-in model |
| 3.2 | `lesson_3_2/prices.py` | list prices per 1M tokens (2026-12-04), output vs input ratio |
| 3.2 | `lesson_3_2/speed.py` | tokens per second of the local model (not a provider benchmark) |
| 3.3 | `lesson_3_3/hello.json` | raw HTTP request body for the curl demo |
| 3.3 | `lesson_3_3/openai_call.py`, `anthropic_call.py`, `gemini_call.py` | one call each, same question |
| 3.3 | `lesson_3_3/chat_history.py` | stateless API: resend the history |
| 3.3 | `lesson_3_3/stream.py` | streaming, time to first text |
| 3.4 | `lesson_3_4/ticket.py` | Pydantic model and its JSON schema |
| 3.4 | `lesson_3_4/validate.py`, `extract.py`, `batch.py` | validate, retry with the error, classify a batch |
| 3.4 | `lesson_3_4/structured.py` | prompt-only (fails) vs structured output (valid) |
| 3.4 | `lesson_3_4/chatbot.py` | checkpoint: CLI chatbot with JSON replies |
| 3.5 | `lesson_3_5/cost.py` | monthly cost for one app on four models |
| 3.5 | `lesson_3_5/levers.py` | cap output, cache the system prompt, use a smaller model |

## Tests
```bash
python tests/test_module3.py      # 9 checks, offline, no server or key needed
python run_demos.py               # re-runs every demo and rewrites _outputs/ (needs the local server)
```
Warning: the narration quotes the timings from `speed.py` and `stream.py` (35 tokens/sec; first text at 0.34 s). Re-running them on another machine gives different numbers.

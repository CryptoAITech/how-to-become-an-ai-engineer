# Module 4 code: Prompt and context engineering

Every snippet shown in the Module 4 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Honest note: no paid API key, local stand-in
The recordings used **no paid LLM API key**. The code uses the official `openai` Python SDK (Responses API) pointed at `local_llm/server.py`, the same small stand-in server as Module 3. It runs the open model **Qwen2.5-0.5B-Instruct** (Apache-2.0) on the CPU with greedy decoding. So the code is real SDK usage, but the answers are those of a tiny model. The failures in the video (wrong labels, an invented "John Doe, MySQL", a guessed Canada answer, injected text bending a summary) are left in on purpose as teaching points. Token counts come from the real `tiktoken` library. The test cases in `lesson_4_4/guard.py` are hand-written.

**To use a real provider:** delete the `base_url=...` argument in `lesson_4_1/support.py`, set your real key in `OPENAI_API_KEY`, and set `MODEL` to a real model name (some files also call the model by name directly).

## Setup
This folder can reuse Module 3's environment (share or copy that module's `.venv`, `hf_home` and `tiktoken_cache`, or create a new venv and `pip install -r requirements.txt`). To set it up from scratch, follow [`../../03-llm-fundamentals/code/README.md`](../../03-llm-fundamentals/code/README.md) (only `openai`, `pydantic` and `tiktoken` are needed for Module 4, plus `torch transformers fastapi uvicorn` for the local server).
Recorded with Python 3.13.5, openai 3.63.0, pydantic 2.14.4, tiktoken 0.14.0.

## Start the local server
```bash
HF_HOME=$PWD/hf_home python local_llm/server.py &      # listens on 127.0.0.1:8800
export LOCAL_LLM=http://127.0.0.1:8800
```

## Files
| Lesson | File | What it shows |
|---|---|---|
| 4.1 | `lesson_4_1/support.py` | client, model name, 8-message test set |
| 4.1 | `lesson_4_1/prompts.py` | vague, clear and few-shot system prompts |
| 4.1 | `lesson_4_1/compare.py` | score each prompt on the test set (0/8, 4/8, 6/8) |
| 4.1 | `lesson_4_1/labels.py` | few-shot plus a `Literal` schema via structured outputs (7/8) |
| 4.2 | `lesson_4_2/docs/*.txt` | five small policy documents |
| 4.2 | `lesson_4_2/budget.py` | 512-token budget: fixed parts, reserve the answer, fill by priority |
| 4.2 | `lesson_4_2/grounding.py` | the same questions with and without documents |
| 4.3 | `lesson_4_3/chat.py` | `ask()` helper and an 8-message conversation |
| 4.3 | `lesson_4_3/window.py` | full history vs a sliding window of the last 4 |
| 4.3 | `lesson_4_3/summary.py` | summary of old turns + last 2 messages |
| 4.3 | `lesson_4_3/long_term.py` | extract facts with a schema, save to `memory.json`, load in a new session |
| 4.4 | `lesson_4_4/emails.py` | two emails with hidden instructions |
| 4.4 | `lesson_4_4/inject.py` | naive vs guarded summarizer prompt (both can fail) |
| 4.4 | `lesson_4_4/check_output.py` | deterministic output check: link domain allowlist |
| 4.4 | `lesson_4_4/guard.py` | tool allowlist, external recipients denied, writes need a human |

## Tests
```bash
python tests/test_module4.py      # 9 checks, offline, no server or key needed
python run_demos.py               # re-runs every demo and rewrites _outputs/ (needs the local server)
```
Warning: the narration quotes the recorded outputs (scores, token counts, answers). With greedy decoding they should repeat on the same setup, but another machine or library version can differ.

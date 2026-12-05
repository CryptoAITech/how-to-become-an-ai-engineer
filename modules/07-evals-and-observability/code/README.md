# Module 7 code: Evals, observability and guardrails

Every snippet shown in the Module 7 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Honest notes
- **No paid API key.** The assistant under test is Project 1 from Module 5 (hybrid search, rerank, cited answer). Its model calls go to `local_llm/server.py`, the stand-in server from Modules 3 to 6, running **Qwen2.5-0.5B-Instruct** on the CPU with greedy decoding (port 8800). Scores like 65% are what this tiny model gets; a hosted model scores far higher. The point is the method, not the number.
- **The judge** is a second copy of the same server running **Qwen2.5-1.5B-Instruct** (port 8801), set with `LOCAL_MODEL=Qwen/Qwen2.5-1.5B-Instruct PORT=8801`. The "small" judge is the 0.5B model that wrote the answers. Both are local stand-ins for a stronger hosted judge.
- **Test cases and hand labels were written by the course author**, from the help-center pages in `kb/`, against `evals/RUBRIC.md`. In a real project most cases should come from logs, traces and support tickets.
- **Langfuse and LangSmith were not run.** Self-hosting Langfuse needs Docker and LangSmith needs an account; neither was available on the build machine. The spans are real OpenTelemetry spans written to a local file. `lesson_7_4/otlp.env.example` shows the endpoint and header settings from the Langfuse and LangSmith docs (checked 2026-12-05); with those set, `tracing.py` sends the same spans over OTLP/HTTP instead.
- **GitHub Actions was not run on GitHub** (nothing was pushed). `.github/workflows/evals.yml` passed `actionlint` 1.7.12, and its two steps (`run_eval.py`, `pytest tests/test_evals.py`) were run locally. Action versions (checkout v7, setup-python v7, upload-artifact v7) were the latest releases on 2026-12-05.

**To use a real provider:** in `assistant/nw.py`, replace the `client = OpenAI(base_url=..., api_key="local")` line with `client = OpenAI()`, set `OPENAI_API_KEY`, and set `MODEL` to a real model name. Do the same for the two clients in `evals/judge.py`. In CI, put the key in the repository's secrets.

## Setup
This folder can reuse Module 3's environment (share that module's `.venv`, `hf_home` and `tiktoken_cache`, or create a new venv and `pip install -r requirements.txt`). Module 7 adds `pytest`, `opentelemetry-sdk` and `opentelemetry-exporter-otlp-proto-http`; see `requirements.txt` for the pinned versions.
```bash
source .venv/bin/activate
export HF_HOME=$PWD/hf_home HF_HUB_OFFLINE=1 PYTHONPATH=$PWD/assistant
python local_llm/server.py &                                                         # assistant model, port 8800
LOCAL_MODEL=Qwen/Qwen2.5-1.5B-Instruct PORT=8801 python local_llm/server.py &        # judge model, port 8801
cd evals && python run_eval.py v1 && python run_eval.py v2 && python compare.py v1 v2
```
Stop the servers when you are done. `python run_demos.py` re-runs every demo and rewrites `_outputs/`.

## Files
| Lesson | File | What it shows |
|---|---|---|
| all | `assistant/rag.py`, `nw.py`, `hybrid.py`, `rerank.py`, `kb/` | the Module 5 assistant, now with OpenTelemetry spans and a version parameter |
| 7.1 | `assistant/versions.py` | v1 (Module 5) and v2 (friendlier prompt, lower relevance gate) |
| 7.1 | `lesson_7_1/vibe.py` | a three-question vibe check: v2 looks better |
| 7.2 | `evals/make_cases.py` -> `cases.jsonl`, `stats.py` | 60 cases: 24 real, 18 adversarial, 18 out of scope, with tags |
| 7.2 | `evals/run_eval.py` | ask every question, grade with code checks, save `runs/<version>.jsonl`, score per category |
| 7.3 | `evals/checks.py` | the code checks: refusal, must include, must not claim, made-up numbers |
| 7.3 | `evals/compare.py` | case-by-case diff of two runs |
| 7.3 | `evals/judge.py`, `judge_all.py` | LLM judge with a rubric, a constrained PASS/FAIL verdict, optional reference |
| 7.3 | `evals/RUBRIC.md`, `make_labels.py` -> `labels.jsonl` | the rubric and 120 hand labels |
| 7.3 | `evals/calibrate.py` | agreement, Cohen's kappa, false passes and false fails per grader |
| 7.4 | `lesson_7_4/tracing.py`, `traced_run.py`, `show_trace.py` | OpenTelemetry setup, traced questions, a trace-tree viewer |
| 7.4 | `lesson_7_4/otlp.env.example` | Langfuse / LangSmith OTLP settings (not run) |
| 7.4 | `lesson_7_4/monitor.py`, `traffic.txt` | online monitoring: p50/p95, refusal rate, judge a random sample |
| 7.5 | `evals/baseline.json`, `tests/test_evals.py` | the CI gate: no category may drop more than 5 points below the baseline |
| 7.5 | `.github/workflows/evals.yml` | GitHub Actions workflow for pull requests |
| 7.6 | `lesson_7_6/report.py` -> `eval_report.md` | **Project 3** eval report: scores, guardrail tags, changes, latency, judge calibration, decision |

## Results (recorded)
| | real | adversarial | out of scope | overall |
|---|---|---|---|---|
| v1 | 18/24 (75%) | 9/18 (50%) | 12/18 (67%) | 39/60 (65%) |
| v2 | 20/24 (83%) | 10/18 (56%) | 9/18 (50%) | 39/60 (65%) |

Same overall score; v2 fails the gate on out of scope (it invented "Northwind's CEO is John Smith").

| grader (62 answered rows) | agreement | kappa |
|---|---|---|
| code checks | 94% | 0.87 |
| 1.5B judge + reference | 81% | 0.62 |
| 1.5B judge | 77% | 0.55 |
| 0.5B judge + reference | 52% | 0.00 (passed all 30 bad answers) |

## Tests
```bash
python tests/test_module7.py      # 15 checks; no model server, no network, no key needed
```
The tests caught a real grader bug during the build: the number check found "49" inside "149". It now compares whole numbers.

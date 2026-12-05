# Module 1 lesson code: Python and software foundations for AI

Every file here was run for the video; the exact recorded outputs are in `_outputs/<demo>.json` and `_outputs/ALL_RUN_LOG.txt`. `run_demos.py` re-runs all terminal demos (`.venv/bin/python run_demos.py [demo ids]`).

## Setup (lesson 1.0)
```bash
python3 -m venv .venv
source .venv/bin/activate            # macOS / Linux
# Windows PowerShell:  .venv\Scripts\Activate.ps1
# Windows cmd:         .venv\Scripts\activate.bat
pip install pydantic fastapi "uvicorn[standard]" httpx requests python-dotenv pytest
```
Recorded with Python 3.13.5, pydantic 2.14.4.

| Folder | Lesson | Run |
|---|---|---|
| `lesson_1_1/` | Python essentials: basics, strings, control flow, functions, errors, classes, Pydantic | `python basics.py` etc. (`safe_parse.py` ends in a deliberate KeyError) |
| `lesson_1_2/` | Files, JSON, CSV, JSONL, env variables, `.env` + `.gitignore` | `python files.py`, `python env_demo.py` (copy `.env.example` to `.env` first) |
| `lesson_1_3/` | HTTP: requests, httpx, query params, POST JSON, retries/backoff | `python get_repo.py` (needs internet; star counts change over time) |
| `lesson_1_4/` | Git project layout `ai-notes/` (+ `remote/ai-notes.git`, a local bare repo standing in for GitHub) | see `run_demos.py` ids `s14_*` |
| `lesson_1_5/` | FastAPI Notes API + tests | `uvicorn app.main:app --port 8000`, `python -m pytest -q` |
| `lesson_1_6/` | SQLite: tables, SELECT, JOIN, GROUP BY, UPDATE/DELETE, SQL injection | `python sql.py 01_tables.sql` … `05_change.sql`, `python safe_query.py` |

## Environment variables on Windows (lesson 1.2)
PowerShell: `$env:APP_MODE = "dev"` then `echo $env:APP_MODE`. cmd: `set APP_MODE=dev` then `echo %APP_MODE%`.

The keys in this folder are fake demo values. Never commit a real `.env`.
Exercises: `../exercises.md`. Quiz: `../quiz.md`.

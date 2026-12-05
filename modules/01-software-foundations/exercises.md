# Module 1 exercises

Work in a fresh virtual environment (`python3 -m venv .venv && source .venv/bin/activate`). Reference code for every lesson is in `code/` (all of it was run for the video; real outputs are in `code/_outputs/`).

## 1.1 Python essentials
Write a Pydantic model `Note` with `title: str` (must not be empty), `body: str`, and `tags: list[str]` (default empty). Create one valid note and print `model_dump_json()`. Then try an empty title, catch `ValidationError`, and print each error.
*Done when:* the bad note prints 1 validation error naming `title`.

## 1.2 Files, JSON and secrets
Save three notes to `data/notes.jsonl` (one JSON object per line), read them back and print each title. Put `MY_API_KEY=fake-123` in a `.env`, load it with python-dotenv and print only the first 4 characters plus the length.
*Done when:* `git status` in that folder does not list `.env`.

## 1.3 HTTP APIs
Call a public JSON API you like (GitHub's `https://api.github.com/repos/<owner>/<repo>` works without a key), print three fields, and wrap the call in a retry helper with a timeout and exponential backoff that does not retry 4xx.
*Done when:* a bad URL prints the 404 once, and an unreachable address gives up after 3 tries.

## 1.4 Git and GitHub
Recreate the `ai-notes` layout (src/, tests/, README.md, requirements.txt, .gitignore, .env.example). Make a first commit, make two commits on a branch, merge it into main, and push to your own GitHub repo.
*Done when:* your GitHub repo shows 3+ commits and no `.env`.

## 1.5 FastAPI
Add `GET /notes` that returns every note to `lesson_1_5/app/main.py`, and a test for it in `tests/test_api.py`.
*Done when:* `python -m pytest -q` shows 4 passed.

## 1.6 SQL
Give the Notes API a SQLite table (`notes(id INTEGER PRIMARY KEY, text TEXT NOT NULL)`), using `?` placeholders for every value, so notes survive a server restart.
*Done when:* you create a note, restart uvicorn, and `GET /notes/1` still returns it.

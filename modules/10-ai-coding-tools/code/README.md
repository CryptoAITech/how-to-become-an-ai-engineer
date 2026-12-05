# Module 10 code: AI coding tools for AI engineers

Everything here ran locally on the machine used to record the course on 2026-12-05. No accounts were created and nobody signed in to anything.

## What is here
- `chatlog/`: a small git repo (SQLite chat-log store) set up for coding agents:
  - `AGENTS.md`: shared instructions that Claude Code, Grok Build (formerly Cursor), Codex and Copilot can all read
  - `CLAUDE.md`: imports `@AGENTS.md` and adds Claude Code specifics
  - `.claude/settings.json`: allow/deny rules (no reading `.env`) and two hooks
  - `.claude/hooks/protect.py` (PreToolUse: blocks edits to secrets) and `.claude/hooks/lint.sh` (PostToolUse: runs ruff)
  - `.claude/agents/security-reviewer.md`: a read-and-report subagent
  - `.cursor/rules/python-sql.mdc`: the same SQL rule as a Grok Build / Cursor project rule
  - `plans/search-feature.md`: an example plan (written by hand to show the format)
  - branch `review/search-and-sort`: the reviewed, fixed feature from lesson 10.3
- `lesson_10_2/codex-config.toml`: Codex sandbox and approval settings
- `lesson_10_3/`: `generate.py` asks a local model (Qwen2.5-Coder-1.5B-Instruct, 4-bit GGUF, via Ollama) for two features;
  its raw replies (`model_reply_*.md`, `ai_store_*.py`), the spec tests, `fixed_store.py`, `try_percent.py`, `REVIEW_CHECKLIST.md`
- `tests/test_hooks.py`: tests for the two hook scripts
- `run_demos.py`: runs every terminal demo shown in the videos, saving the real output in `_outputs/`
- `docs/TOOLS.md` (comparison), `docs/SOURCES.md` (dated links), `docs/raw/` (doc copies)

## What was NOT run (honest notes)
- Claude Code 2.1.337 and Codex CLI 0.174.0 were installed from npm only to show `--version` and `--help`.
  No prompts were sent to them. The hooks were tested by feeding them the documented JSON on stdin,
  not inside a live Claude Code session. The subagent and the plan-mode flow are shown as files, not live runs.
- Grok Build (formerly Cursor) and GitHub Copilot were not installed or used; they are described from their docs.
- The "AI-written code" comes from a small local model, not from the tools above. Bigger models write different code;
  the review steps are the same.

## Run it
```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
cd chatlog && ../.venv/bin/pytest -q && ../.venv/bin/ruff check . && ../.venv/bin/bandit -q -r chatlog
cd .. && PATH=$PWD/.venv/bin:$PATH .venv/bin/pytest -q tests
```

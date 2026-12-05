# chatlog — instructions for coding agents

## Commands
- Install: `pip install -e . pytest ruff bandit`
- Test: `pytest -q`
- Lint: `ruff check .`
- Security scan: `bandit -q -r chatlog`

## Rules
- SQL: always use `?` placeholders. Never build SQL with f-strings.
- Never read, print or edit `.env`. Use `.env.example` for new settings.
- Every new function gets a test in `tests/`.
- Keep functions small; type hints on public functions.

## Done means
- `pytest -q`, `ruff check .` and `bandit -q -r chatlog` all pass.

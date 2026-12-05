# Review checklist for AI-written code

1. Read the plan first. Does the diff do that, and only that?
2. `git diff --stat`: are the changed files the ones you expected?
3. Read every changed line. Unasked-for behavior is a bug.
4. Tests from the plan, written by you: edge cases, bad input.
5. `pytest -q` and `ruff check .` pass.
6. `bandit -q -r <pkg>`: read each finding, fix or justify it.
7. Secrets: scan the diff; `.env` stays git-ignored.
8. New dependencies? Check the name, the owner and the license.
9. Commit on a branch. Merge only after CI is green.

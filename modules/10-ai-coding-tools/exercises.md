# Module 10 exercises

Setup is in `code/README.md`. The practice repo is `code/chatlog/`; the reviewed fix is on its `review/search-and-sort` branch. Everything was run locally for the video. Claude Code and the Codex CLI were installed only to show `--version`/`--help`, the hooks were tested with the documented JSON on stdin (not in a live session), and Grok Build (formerly Cursor) and Copilot were not used. If you sign up for any of these tools, check its pricing and data settings first, and work on a copy of the repo.

## 10.1 Claude Code workflow
Write an AGENTS.md for one of your own projects (commands, rules, what "done" means), and a CLAUDE.md that imports it. Add a PreToolUse hook that blocks edits to one file that must never change (a lock file, a migration, a secrets folder), and test it by piping the documented JSON into it, the way `code/tests/test_hooks.py` does.
*Done when:* both files are under 50 lines, your hook exits 2 with a clear message for the protected file and 0 for a normal one, and you have a test that proves both.

## 10.2 Cursor (Grok Build) and Codex: when to use which
Pick one real task from your backlog. Write down which tool you'd use (Claude Code, Grok Build, Codex or Copilot) and why, using the table in `code/docs/TOOLS.md`: where you're working, how much isolation you need, and where the result should land. Then re-check one fact from that table in the tool's current docs.
*Done when:* you have a three-sentence decision with one dated doc link, and you've noted anything that changed since December 5, 2026.

## 10.3 Reviewing AI-written code
Ask any coding model (a local one like ours is fine) for a third feature in `chatlog`: `delete_messages(conn, user, before_id)`. Before reading its code, write tests from a short plan: deletes only that user's rows, only below the ID, and rejects a negative ID. Then run the full gate: `git diff --stat`, `pytest -q`, `ruff check .`, `bandit -q -r chatlog`, `detect-secrets scan chatlog tests`.
*Done when:* you've recorded every finding with "fixed" or "safe because...", all checks pass on a branch, and you can name one thing the scanners could not have caught.

## Stretch: automate the gate
Add a GitHub Actions job (see Modules 7 and 9) that runs pytest, ruff, bandit and detect-secrets on every pull request, and fails the build on a new finding.
*Done when:* a pull request with an f-string SQL query fails CI, and the fixed version passes.

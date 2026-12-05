# Plan: search a user's messages by keyword

Goal: `search_messages(conn, user, keyword)` returns that user's
(role, text) pairs whose text contains the keyword, oldest first.

Steps
1. Add `search_messages` to `chatlog/store.py`, using `?` placeholders
   and `LIKE` with the keyword escaped.
2. Add tests: finds matches, ignores other users, treats `%` and `'`
   in the keyword as plain text (no SQL injection).
3. Run pytest, ruff, bandit. Ask security-reviewer to check the diff.

Out of scope: full-text search, pagination.

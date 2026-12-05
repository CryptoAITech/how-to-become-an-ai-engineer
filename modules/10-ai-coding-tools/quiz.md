# Module 10 quiz: AI coding tools for AI engineers

12 questions. Answers at the bottom.

1. Name three things worth putting in a project's CLAUDE.md or AGENTS.md, and one reason to keep the file short.
2. Our repo has both a CLAUDE.md and an AGENTS.md. Which one does Claude Code read by default, and how does our CLAUDE.md make sure the shared rules still load?
3. What does plan mode change about how Claude Code works, and name two ways to turn it on.
4. A `PreToolUse` hook script exits with code 2 and prints "Blocked: .env is protected." to stderr. What happens to the tool call, and what does Claude see?
5. Our `.claude/settings.json` denies `Bash(git push *)`. If someone also added an allow rule for `Bash(git push origin main)`, would that push run without asking? Why?
6. Our security-reviewer subagent has the tools `Read, Grep, Glob, Bash` and instructions to never edit files. Why is "never edits files" not a hard guarantee, and what still protects the repo?
7. Multiple choice. As of December 2026, Cursor is:
   - A. Shut down and replaced by Codex
   - B. Renamed Grok Build, with the editor, agent and rule files carried over
   - C. Merged into GitHub Copilot
   - D. Unchanged
8. A Grok Build (formerly Cursor) rule has `alwaysApply: false`, a `globs` pattern and no description. When is it included?
9. Name Codex's three sandbox levels, and say what the docs call the `workspace-write` + `on-request` pair.
10. The local model's `search_messages` used `?` placeholders. Why did a search for `%` still return all four of the user's messages, and why did ruff and bandit not catch it?
11. Bandit flagged the AI's `list_messages` (B608, medium), but only allowlisted column names could reach the query. Was it a real vulnerability? What did we do about it, and why not just add `# nosec`?
12. Multiple choice. Which item is *not* part of the review gate from lesson 10.3?
    - A. Tests you wrote from the plan, including edge cases
    - B. `git diff --stat` to confirm which files changed
    - C. Asking the same AI tool whether its code is secure, and merging if it says yes
    - D. A secret scan, with `.env` kept git-ignored

---

## Answers

1. Any three of: the exact install/test/lint/scan commands, house rules (e.g. SQL placeholders, never touch `.env`), what "done" means, project conventions. Keep it short (the Claude Code docs suggest under 200 lines per file) because long files cost context and get followed less reliably.
2. When a CLAUDE.md exists, Claude Code reads it instead of AGENTS.md. Our CLAUDE.md imports the shared file with `@AGENTS.md`, so the rules live in one place and every tool reads the same text.
3. In plan mode Claude reads files and proposes a plan but makes no edits until you approve it. Turn it on with `claude --permission-mode plan`, or press Shift+Tab until the status bar shows plan mode is on.
4. The tool call is blocked. Claude receives the hook's stderr ("Blocked: .env is protected.") as the reason, prefixed with the event and tool name.
5. No. Claude Code checks deny rules first (deny, then ask, then allow), so an allow rule can't carve an exception out of a deny rule.
6. Bash can still change files (for example with `sed -i` or a redirect), so the instruction is a request, not a wall. The deny rules in settings and the PreToolUse hook still apply, and a human reviews the diff.
7. B. Cursor was renamed Grok Build on November 30, 2026; Cursor's docs now redirect to Grok Build's docs.
8. It's auto-attached when a file matching the glob is in context.
9. `read-only`, `workspace-write` and `danger-full-access`. The docs call `workspace-write` + `on-request` the "Auto" preset, recommended for version-controlled folders.
10. In SQL `LIKE`, `%` is a wildcard that matches anything, and the keyword was put into the pattern unescaped. It's not injection (the value is still a bound parameter), so scanners looking for risky shapes see nothing wrong; only a test of the intended behavior catches it.
11. Not exploitable as written, but one careless edit away (and the unrequested `DESC` was a real behavior bug). We replaced the f-string with one complete, fixed query per allowed column, so no SQL is built from input. `# nosec` would hide the warning and leave the risky pattern in place; fix it or write down why it's safe.
12. C. The AI's own opinion is not a gate; tests, scanners and a human review are.

# AI coding tools: what each one is and when to reach for it
Written from the official docs, read 2026-12-05 (links in SOURCES.md). Products change fast: re-check before you rely on a detail.

| Tool | Where it runs | Project instructions | Guardrails | Reach for it when |
|---|---|---|---|---|
| Claude Code (Anthropic) | Terminal first; also IDE and desktop | CLAUDE.md (can import @AGENTS.md); reads AGENTS.md if there is no CLAUDE.md | permission modes incl. plan; allow/deny rules; hooks (PreToolUse can block); subagents | multi-file work driven from the terminal; you want scripted guardrails (hooks) and specialist subagents; headless `claude -p` |
| Grok Build, formerly Cursor (SpaceXSI; renamed 2026-11-30) | Editor app (Agents Window) + Terminal UI; Cloud Agents | `.cursor/rules/*.mdc` (alwaysApply / globs / description); AGENTS.md | plan mode (Shift+Tab); run modes; Agent Review (`/agent-review`, BUGBOT.md) | you want to stay in an editor: Tab completion, inline diffs, model choice; parallel Cloud Agents that open PRs |
| Codex (OpenAI) | CLI, IDE extension, desktop app, Codex Cloud, GitHub Action | AGENTS.md (global ~/.codex, then repo root down to cwd) | OS-enforced sandbox; network off by default; `--sandbox` read-only / workspace-write / danger-full-access; `--ask-for-approval` | you want a hard sandbox; scripted runs (`codex exec`) in CI; `codex review` before a commit; hand-offs to the cloud |
| GitHub Copilot | GitHub.com, mobile, IDEs, Copilot CLI and app | `.github/copilot-instructions.md`; AGENTS.md (nearest wins) | cloud sandboxes / Actions runners; work lands as a PR you review | your team lives in GitHub issues and PRs: assign work, get a PR, request a Copilot review |

Rule of thumb from this module:
1. Write AGENTS.md once: all four tools can read it.
2. Pick the surface by where you are working (terminal, editor, GitHub) and how much isolation you need.
3. Whatever writes the code, the same review gate applies: plan, diff, tests, linters, security scan, human merge.

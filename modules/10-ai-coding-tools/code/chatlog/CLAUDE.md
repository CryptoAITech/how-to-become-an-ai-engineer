# chatlog

@AGENTS.md

## Claude Code specifics
- For any change touching more than one file, start in plan mode
  and save the approved plan to `plans/`.
- Use the `security-reviewer` subagent before you say a task is done.
- Hooks in `.claude/settings.json` block edits to secrets and run
  the linter after each edit. If a hook blocks you, say so and stop.

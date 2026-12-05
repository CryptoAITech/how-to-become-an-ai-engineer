# Module 10 sources (all read 2026-12-05; raw copies in docs/raw/)

## Claude Code (Anthropic) — code.claude.com/docs
- Memory / CLAUDE.md / AGENTS.md: https://code.claude.com/docs/en/memory  (raw/m10_cc_memory.md)
  - `/init`; keep each CLAUDE.md under 200 lines; `@path` imports; CLAUDE.local.md; .claude/rules/
  - Reads AGENTS.md when there is no CLAUDE.md (v2.1.277+); a CLAUDE.md can import @AGENTS.md
- Hooks reference: https://code.claude.com/docs/en/hooks  (raw/m10_cc_hooks.txt)
  - PreToolUse can block; exit 2 = block, stderr is the reason; PostToolUse exit 2 shows stderr to Claude
- Subagents: https://code.claude.com/docs/en/sub-agents  (.claude/agents/*.md, name/description/tools/model)
- Settings & permissions: https://code.claude.com/docs/en/settings , /permissions  (deny Read(./.env))
- Common workflows (plan mode, `claude --permission-mode plan`, Shift+Tab, "⏸ plan mode on"): /common-workflows
- Installed locally to show version/help only (no login): Claude Code 2.1.337 (npm @anthropic-ai/claude-code)

## Codex (OpenAI) — docs moved to learn.chatgpt.com (developers.openai.com/codex/llms.txt points there)
- Codex CLI: https://learn.chatgpt.com/docs/codex/cli  (install, `codex exec`, `codex review`, `codex cloud`, /permissions)
- AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md  (global ~/.codex + repo root down; 32 KiB default)
- Approvals & security: https://learn.chatgpt.com/docs/agent-approvals-security
  - OS-enforced sandbox; network off by default; Auto = workspace-write + on-request; read-only for planning
- Codex Cloud: https://learn.chatgpt.com/docs/cloud ; IDE extension: https://learn.chatgpt.com/docs/codex/ide
- Installed locally to show version/help only (no login): codex-cli 0.174.0 (npm @openai/codex)

## Cursor -> Grok Build (SpaceXSI) — cursor.com/docs now redirects (308) to docs.grok.com/build
- Rename on 2026-11-30: e.g. Business Insider, 2026-11-30, https://www.businessinsider.com/spacex-rebrands-cursor-as-grokbuild-push-to-own-ai-coding-2026-11
- Rules (.cursor/rules/*.mdc: alwaysApply / globs / description; AGENTS.md supported): https://docs.grok.com/build/agents-window/rules
- Plan mode (Shift+Tab): https://docs.grok.com/build/agents-window/agent/plan-mode
- Cloud Agents: https://docs.grok.com/build/agents-window/guides/cloud-agents
- Agent Review (/agent-review, reads BUGBOT.md): https://docs.grok.com/build/agents-window/agent/agent-review
- Agent overview (model choice): https://docs.grok.com/build/agents-window/agent/overview

## GitHub Copilot — docs.github.com
- Copilot on GitHub.com / cloud agent: https://docs.github.com/en/copilot/concepts/agents/coding-agent/about-coding-agent
  (new "Copilot in the cloud" for paid plans from 2026-10-28)
- Repository instructions (.github/copilot-instructions.md; AGENTS.md, nearest wins):
  https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions

## Stats
- Stack Overflow Developer Survey 2026, "Trust in AI tools": 48.0% trust AI output "when I can easily verify the output";
  6.6% trust it "for many tasks, including important work decisions". https://survey.stackoverflow.co/2026/ai/data/ai-trust
- Veracode press release, 2026-10-29: share of AI code-generation tasks with a vulnerability fell from 44% to 38%
  (18 models, 4 languages, 4 CWE categories). https://www.veracode.com/press-release/veracode-finds-first-meaningful-gain-in-ai-code-security-since-2025-as-average-pass-rate-hits-62/

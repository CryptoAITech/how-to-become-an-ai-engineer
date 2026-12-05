# Module 6 exercises

Setup is in `code/README.md` (Module 3's environment plus langgraph, openai-agents and mcp, and the local stand-in server). Reference code for every lesson is in `code/`. All of it was run for the video, and the recorded outputs are in `code/_outputs/`. The model is a tiny local one that makes many tool mistakes; use a hosted model if you have a key, and compare.

## 6.1 Tool calling
Add a third tool to `code/lesson_6_1/tools.py` (for example `list_orders(status)`), then add three questions for it to `tool_choice.py`.
*Done when:* you have auto and required scores for 11 questions, and can name the question where the model picked the wrong tool.

## 6.2 The agent loop
Add a time limit (for example 20 seconds) to `run_agent` in `code/lesson_6_2/agent.py`, and make `stuck.py` hit it instead of the step limit.
*Done when:* the loop returns a clear "stopped: time limit" answer, and you can say which of the three limits you would set first in production, and why.

## 6.3 Frameworks
Add a conditional edge in `code/lesson_6_3/graph.py` that routes to a "refuse" node when the model asks for a tool not in `FUNCS`.
*Done when:* an invented tool name ends in your refuse node, and you can compare the graph with the equivalent 3 lines in `agent.py`.

## 6.4 MCP
Add a fourth, read-only tool to `code/lesson_6_4/server.py` (for example `orders_for_customer(name)`). Run `client.py` to check it, then connect the server to Claude Code or Cursor with `connect.sh` / `.cursor/mcp.json` (these were not tested for the video; note anything that needed changing).
*Done when:* your MCP client lists four tools and answers a question using the new one.

## 6.5 Guardrails
Add a second write tool (for example `save_note`) to `code/lesson_6_5/guard.py`, put it in `WRITES`, and add a validation pattern for one of its arguments.
*Done when:* you have saved traces for all three failure kinds (blocked, denied, invalid) for your new tool, and one approved success.

## 6.6 Projects 2 and 4
**Project 2: research agent.** Extend `code/lesson_6_6/research_agent.py` for a topic you care about.
*Done when:* it has a tool allowlist, step and token budgets and retries, asks for approval on every write, and you have at least **3 saved failure traces** with a sentence on each (what failed, what you changed).

**Project 4: MCP server for a real API.** Pick a public API with a free tier (weather, books, transit, GitHub issues) and write an MCP server for it, modeled on `crypto_mcp.py`.
*Done when:* it has at least 3 documented tools, works from at least one MCP client (include a screenshot), handles bad input and rate limits (429), and has a README listing every tool, its arguments, and its limits.

## Checkpoint
Build an agent that uses three or more tools safely: allowlist, budgets, human approval for every write, and a saved trace for each failure. Run it on ten questions, and write down which tool mistakes it made.

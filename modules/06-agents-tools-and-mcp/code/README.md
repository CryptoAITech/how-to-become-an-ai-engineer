# Module 6 code: Agents, tool use and MCP

Every snippet shown in the Module 6 videos is in this folder and was actually run. The real outputs are recorded in `_outputs/<demo>.json` (written by `run_demos.py`).

## Honest note: no paid API key, local model
The recordings used **no paid model API key**.
- **Model:** the official `openai` Python SDK (Responses API) pointed at `local_llm/server.py`, the stand-in server from Modules 3 to 5, running **Qwen2.5-0.5B-Instruct** (Apache-2.0) on the CPU with greedy decoding. For Module 6 the server gained **tool calling**: it renders the `tools` list into the Qwen chat template and parses `<tool_call>` blocks back into `function_call` items. For `tool_choice="required"` it prefills the start of the call, and it repairs a missing closing brace or raw newlines inside the call's JSON (real providers use constrained decoding for this). All of that is in the docstring.
- A model this small often skips tools, invents tool names (`cancel_order`, `refund_order`, `delete_notes`), invents arguments, and misreads results. The video keeps every one of those failures; a hosted model is much better at tool use.
- **`search_help`** embeds the help-center sections (`kb/`, from Module 5, plus one new "Delayed orders" section written for this module) with the open MiniLM model, locally.
- **Real public APIs (not LLMs):** `web_search` calls the Wikipedia search API; the Project 4 server calls CoinGecko's free price API. Neither needs a key. **Crypto prices are live values at recording time** and will differ when you run it (`_outputs/s66_crypto.json` has the recorded ones).
- **Human approvals** in lessons 6.5 and 6.6 are scripted yes/no replies so the recording is repeatable. In an app, `approve()` is a button.
- **Claude Code and Cursor:** `lesson_6_4/connect.sh` and `.cursor/mcp.json` were written from the current docs (code.claude.com/docs/en/mcp, cursor.com/docs/mcp). They were **not tested in those apps** on the build machine. If a flag or key has changed, follow the docs.

**To use a real provider:** in `nw6.py`, replace the `client = OpenAI(base_url=..., api_key="local")` line with `client = OpenAI()`, set `OPENAI_API_KEY`, and set `MODEL` to a real model name. For the Agents SDK files, delete the `set_default_openai_client(...)` and `set_tracing_disabled(...)` lines.

## Setup
This folder can reuse Module 3's environment (share that module's `.venv`, `hf_home` and `tiktoken_cache`, or create a new venv and `pip install -r requirements.txt`). Module 6 **adds packages**:
```bash
source .venv/bin/activate
pip install langgraph==1.2.25 openai-agents==0.26.2 mcp==2.3.0     # langchain-core 1.9.0 comes with langgraph
python data/make_db.py                                              # creates data/northwind.db (made-up orders)
```
Recorded with Python 3.13.5, openai 3.63.0, langgraph 1.2.25, openai-agents 0.26.2, mcp 2.3.0. Note `mcp` 2.x renamed `FastMCP` to `MCPServer` (`from mcp.server.mcpserver import MCPServer`); older tutorials use the old name.

## Run things
```bash
export PYTHONPATH=$PWD:$PWD/lesson_6_1:$PWD/lesson_6_2:$PWD/lesson_6_5     # shared helpers (nw6.py, tools.py, agent.py, tracelog.py)
export HF_HOME=$PWD/hf_home HF_HUB_OFFLINE=1
python local_llm/server.py &                                 # the model; listens on 127.0.0.1:8800
export LOCAL_LLM=http://127.0.0.1:8800
cd lesson_6_1 && python one_call.py
```
Stop the server when you are done (`kill %1`). `python run_demos.py` re-runs every demo and rewrites `_outputs/` (it also deletes the generated `traces/`, `drafts/` and `notes.db` first).

## Files
| Lesson | File | What it shows |
|---|---|---|
| all | `nw6.py` | shared helpers: LLM client, the orders database, `get_order()`, `search_help()`, `show()` |
| all | `data/make_db.py`, `kb/*.md` | five made-up orders (SQLite); the Northwind help center |
| 6.1 | `lesson_6_1/tools.py` | tool schemas, the name-to-function map, the system prompt |
| 6.1 | `lesson_6_1/one_call.py` | one tool-call round trip by hand |
| 6.1 | `lesson_6_1/tool_choice.py` | auto vs required on 8 questions (4/8 vs 5/8) |
| 6.2 | `lesson_6_2/agent.py` | the loop: plan, act, observe, with a step limit and a token budget |
| 6.2 | `lesson_6_2/run.py` | a good run, and a run where the model invents `cancel_order` |
| 6.2 | `lesson_6_2/stuck.py` | an agent that loops until the step limit |
| 6.2 | `lesson_6_2/workflow.py` | the same task as a fixed code workflow |
| 6.3 | `lesson_6_3/graph.py` | the agent as a LangGraph `StateGraph` |
| 6.3 | `lesson_6_3/sdk.py` | the agent with the OpenAI Agents SDK |
| 6.4 | `lesson_6_4/server.py` | an MCP server with three read-only tools (stdio) |
| 6.4 | `lesson_6_4/client.py` | an MCP client: list tools, call two |
| 6.4 | `lesson_6_4/agent_mcp.py` | the Agents SDK using the MCP server |
| 6.4 | `lesson_6_4/connect.sh`, `.cursor/mcp.json` | connect it to Claude Code and Cursor (untested here) |
| 6.5 | `lesson_6_5/guard.py` | allowlist, argument validation, human approval for writes, retries |
| 6.5 | `lesson_6_5/tracelog.py`, `agent.py`, `run.py` | failure traces (`traces/`), a guarded agent, four scenes |
| 6.6 | `lesson_6_6/research_agent.py`, `run_research.py` | **Project 2** research agent: web search, notes database, email drafts |
| 6.6 | `lesson_6_6/crypto_mcp.py`, `crypto_client.py`, `README_crypto_mcp.md` | **Project 4** MCP server for CoinGecko: 3 tools, cache, rate-limit handling |

## Tests
```bash
python tests/test_module6.py      # 13 checks; no model server, no network, no key needed
```
Warning: the narration quotes recorded outputs. A tiny model with greedy decoding should repeat on the same setup, but wording, tokens and (for the live APIs) Wikipedia results and crypto prices can differ.

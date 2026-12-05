# Module 6 quiz: Agents, tool use and MCP

14 questions. Answers at the bottom.

1. A model "calls a function". What does it actually produce, and who runs the function?
2. In `one_call.py`, what two things do we append to the history before the second request, and why does the output need the same `call_id`?
3. What do `tool_choice` auto and required do? In `tool_choice.py`, which got more of the 8 questions right, and what was the catch with the other?
4. What are the three steps of the agent loop, and what are the two ways it stops?
5. In `run.py`, the model asked for `cancel_order`, a tool that doesn't exist. What did `act()` do, and why is that better than raising an exception?
6. In `stuck.py`, why did the agent hit its limit, and what does it show about step limits and token budgets?
7. The `workflow.py` version of the same task used one model call. When is a workflow better than an agent, and when do you need an agent?
8. Name two things LangGraph or the Agents SDK give you that a 20-line loop doesn't, and one case where you should skip a framework.
9. What problem does MCP solve? Name its three parts and the transport used for a local server.
10. In `agent_mcp.py`, "Which orders are delayed right now?" worked but "Do you ship to Canada?" gave a wrong "yes". Was that an MCP failure? What was it?
11. Why is a `ToolError` used in the crypto server instead of a plain exception?
12. Name the four layers of `guard.py`, in order. Why does validation run before the human is asked?
13. Why is human approval required for writes but not for reads? What makes an approval request good?
14. Project 2 needs at least three saved failure traces. Which kinds did we save, and what will you do with them in Module 7?

---

## Answers

1. Text: a request naming a function and its JSON arguments. Your code decides whether to run it, runs it, and sends the result back. The model never executes anything.
2. The model's function-call item and a `function_call_output` item with the result. The `call_id` ties each result to the request it answers, which matters when a model makes several calls in one turn.
3. Auto lets the model decide whether to call a tool; required forces a call. Auto got 4 of 8 right (the tiny model often answered without looking anything up); required got 5 of 8 but called tools for small talk and invented an order ID for the laptop question. So: required for the first step of a lookup, auto after.
4. Plan (the model decides: answer or call a tool), act (our code runs the tool), observe (the result goes back to the model). It stops when the model answers without a tool call, or when we stop it (step limit, token budget, time limit).
5. It returned `{"error": "there is no tool named cancel_order"}` as the tool result. The model reads that and can recover or apologize; an exception would crash the loop, and nothing ran either way.
6. After finding the policy on step one, the model kept searching "delayed orders" and never looked up the order or called `final_answer`. The 5-step limit stopped it (2,825 tokens). Without limits it would loop. Limits cap tool calls; budgets cap cost.
7. When you already know the steps. The workflow (find the ID, look it up, search the policy, one model call) gave the correct options in 212 tokens. Use an agent when the next step depends on what you find and you can't write the plan in advance.
8. Any two of: state across steps, branching and retries, tracing, pausing for a human and resuming, handoffs between agents. Skip a framework for a fixed workflow, or when the loop fits on one screen and you want to read every line.
9. Every app needing its own plugin for every service. MCP is one open standard (introduced by Anthropic in November 2024): write a server once and any MCP client can use it. Parts: host (the app), client, server. Local servers use stdio (standard input and output); remote ones use HTTP.
10. No, the protocol worked. The model's query ("shipping") found the wrong section (Costs and speed), and the model filled the gap with "yes". MCP connects tools; it doesn't make the model use them well.
11. A `ToolError`'s message is sent to the client, so the model or user sees something actionable ("coins must be 1-10 CoinGecko ids"). Other exceptions are masked by the SDK.
12. Allowlist (is this tool permitted?), argument validation (patterns for order IDs and recipient domain), human approval (for writes only), then retries with backoff for flaky tools. Validating first means nobody is asked to approve something that is invalid anyway (the `evil-mail.com` case).
13. A read changes nothing; a write (save, send, pay, delete) can't be undone by the model. A good request shows exactly what will happen (who, what, where), defaults to no, and asks only for writes.
14. Blocked (an invented `refund_order`, `delete_notes`), denied (the human said no to an email), and invalid (a bad recipient address). Each is a ready-made test case: in Module 7 we turn traces like these into evals and run them on every change.

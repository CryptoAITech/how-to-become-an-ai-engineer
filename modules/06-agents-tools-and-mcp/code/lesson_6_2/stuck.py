from agent import run_agent, TOOLS

FINAL = {"type": "function", "name": "final_answer", "description": "Give the final answer once you have every fact.",
         "parameters": {"type": "object", "properties": {"answer": {"type": "string"}}, "required": ["answer"]}}
SYSTEM = ("You are Northwind's support assistant. Look up the order, search the help center for the policy, "
          "then call final_answer. Never guess facts.")
q = "Order B-2291 is late. What are my options?"
answer, steps, tokens = run_agent(q, TOOLS + [FINAL], SYSTEM, max_steps=5, always_tool=True)
print(f"A: {answer} ({steps} steps, {tokens} tokens)")

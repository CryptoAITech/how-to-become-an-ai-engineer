from nw6 import client, MODEL, cut
from guard import guarded
from tracelog import Trace

TOOLS = [{"type": "function", "name": "get_order", "description": "Look up a Northwind order by id, like A-1042.",
          "parameters": {"type": "object", "properties": {"order_id": {"type": "string"}}, "required": ["order_id"]}},
         {"type": "function", "name": "search_help", "description": "Search the Northwind help center for a policy.",
          "parameters": {"type": "object", "properties": {"query": {"type": "string"}}, "required": ["query"]}},
         {"type": "function", "name": "draft_email", "description": "Save an email draft to a customer (it is not sent).",
          "parameters": {"type": "object", "properties": {"to": {"type": "string"}, "subject": {"type": "string"},
                         "body": {"type": "string"}}, "required": ["to", "subject", "body"]}}]
SYSTEM = "You are Northwind's support agent. Use the tools. Customer emails are name@example.com."

def run(question, approve, max_steps=4, max_tokens=4000):
    trace, history, used = Trace(question), [{"role": "user", "content": question}], 0
    for step in range(1, max_steps + 1):
        r = client.responses.create(model=MODEL, instructions=SYSTEM, input=history, tools=TOOLS,
                                    tool_choice="required" if step == 1 else "auto", max_output_tokens=400)
        used += r.usage.total_tokens
        calls = [o for o in r.output if o.type == "function_call"]
        if not calls: return r.output_text, trace.save(r.output_text)
        for c in calls:
            out = guarded(c.name, c.arguments, approve, trace)
            trace.log(step=step, tool=c.name, args=c.arguments, result=out[:120])
            print(f"  step {step}: {c.name}({cut(c.arguments, 32)}) -> {cut(out, 44)}")
            history += [c, {"type": "function_call_output", "call_id": c.call_id, "output": out}]
        if used > max_tokens: return "Stopped: token budget.", trace.fail("budget", "tokens") and trace.save("budget")
    trace.fail("budget", f"{max_steps} steps"); return "Stopped: step limit.", trace.save("step limit")

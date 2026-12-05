import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lesson_6_1"))
from nw6 import client, MODEL
from tools import TOOLS, FUNCS, SYSTEM

def act(name, arguments):                        # run one tool call; errors go back to the model as text
    if name not in FUNCS: return json.dumps({"error": f"there is no tool named {name}"})
    try: return FUNCS[name](**json.loads(arguments))
    except Exception as e: return json.dumps({"error": str(e)})

def run_agent(question, tools=TOOLS, system=SYSTEM, max_steps=5, max_tokens=4000, always_tool=False):
    history, used = [{"role": "user", "content": question}], 0
    for step in range(1, max_steps + 1):
        r = client.responses.create(model=MODEL, instructions=system, input=history, tools=tools,
                                    tool_choice="required" if step == 1 or always_tool else "auto")   # plan
        used += r.usage.total_tokens
        calls = [o for o in r.output if o.type == "function_call"]
        if not calls: return r.output_text, step, used                    # no tool asked: final answer
        for c in calls:
            if c.name == "final_answer": return json.loads(c.arguments)["answer"], step, used
            result = act(c.name, c.arguments)                                               # act
            print(f"  step {step}: {c.name}({c.arguments}) -> {result[:40]}")
            history += [c, {"type": "function_call_output", "call_id": c.call_id, "output": result}]  # observe
        if used > max_tokens: return "Stopped: token budget used up.", step, used
    return "Stopped: step limit reached.", max_steps, used

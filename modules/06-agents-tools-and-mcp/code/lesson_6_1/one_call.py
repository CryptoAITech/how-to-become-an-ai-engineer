import json
from nw6 import client, MODEL, show
from tools import TOOLS, FUNCS, SYSTEM

history = [{"role": "user", "content": "Has A-1077 shipped yet?"}]
r = client.responses.create(model=MODEL, instructions=SYSTEM, input=history, tools=TOOLS)
call = r.output[0]                                           # the model asks; it does not run anything
print("1. model asks for:", call.name, call.arguments)

result = FUNCS[call.name](**json.loads(call.arguments))      # WE run the function
show("2. we run it:      ", result)

history += [call, {"type": "function_call_output", "call_id": call.call_id, "output": result}]
r = client.responses.create(model=MODEL, instructions=SYSTEM, input=history, tools=TOOLS)
show("3. model answers:  ", r.output_text)

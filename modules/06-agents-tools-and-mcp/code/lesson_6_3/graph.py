import json, operator
from typing import Annotated, TypedDict
from langgraph.graph import StateGraph, START, END
from nw6 import client, MODEL, show
from tools import TOOLS, SYSTEM
from agent import act

class State(TypedDict):
    history: Annotated[list, operator.add]          # each node returns new items; LangGraph appends them
def model(state):                                    # node 1: ask the model
    first = len(state["history"]) == 1
    r = client.responses.create(model=MODEL, instructions=SYSTEM, input=state["history"], tools=TOOLS,
                                tool_choice="required" if first else "auto")
    return {"history": [o.model_dump(exclude_none=True) for o in r.output]}

def tools(state):                                    # node 2: run every tool call the model asked for
    calls = [i for i in state["history"] if i.get("type") == "function_call"][-1:]
    return {"history": [{"type": "function_call_output", "call_id": c["call_id"],
                         "output": act(c["name"], c["arguments"])} for c in calls]}

def route(state): return "tools" if state["history"][-1].get("type") == "function_call" else END

g = StateGraph(State)
g.add_node("model", model); g.add_node("tools", tools)
g.add_edge(START, "model"); g.add_conditional_edges("model", route); g.add_edge("tools", "model")
app = g.compile()

out = app.invoke({"history": [{"role": "user", "content": "Where is my order A-1042?"}]}, {"recursion_limit": 8})
for item in out["history"]: print(item.get("type", "user"), item.get("name", ""), item.get("output", "")[:50])
show("A: ", out["history"][-1]["content"][0]["text"])

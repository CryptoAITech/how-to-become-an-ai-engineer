from nw6 import client, MODEL
from tools import TOOLS, SYSTEM

TESTS = [("Where is my order A-1042?", "get_order"), ("What's the status of order B-2210?", "get_order"),
         ("Has A-1077 shipped yet?", "get_order"), ("How long do I have to return a laptop?", "search_help"),
         ("Do you ship to Canada?", "search_help"), ("Is CarePlus worth it?", "search_help"),
         ("Hi there!", None), ("Thanks, bye!", None)]                  # None = should just answer
for choice in ("auto", "required"):
    right = 0
    for q, want in TESTS:
        o = client.responses.create(model=MODEL, instructions=SYSTEM, input=q, tools=TOOLS, tool_choice=choice).output[0]
        got = o.name if o.type == "function_call" else None
        right += got == want
        if got != want: print(f"  {choice:8} miss: {q!r} -> {got or 'answered'} {getattr(o, 'arguments', '')}")
    print(f"tool_choice={choice}: {right}/{len(TESTS)} right")

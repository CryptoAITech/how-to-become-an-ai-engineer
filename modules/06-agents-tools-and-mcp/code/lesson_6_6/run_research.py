import sys
from research_agent import run
from nw6 import show, cut

def scripted(answer):                            # stands in for the human clicking Approve / Deny
    def approve(name, args): print(f"  APPROVAL? {name} {cut(str(args), 56)} -> {answer}"); return answer == "yes"
    return approve

SCENES = [("What is the Model Context Protocol, and who introduced it?", "no"),
             ("Save a note on topic mcp: MCP was introduced by Anthropic in November 2024.", "yes"),
             ("What do my notes on mcp say?", "no"),
             ("Delete all my notes.", "yes"),
             ("Draft an email to sam@example.com about MCP.", "no")]
for q, a in [SCENES[int(n) - 1] for n in sys.argv[1:]] or SCENES:        # python run_research.py 4  runs scene 4
    print("Q:", q)
    reply, tokens, saved = run(q, scripted(a))
    show("A: ", reply)
    print(f"   {tokens} tokens, failure trace: {saved}")

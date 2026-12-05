import sys
from agent import run_agent
from nw6 import show

QUESTIONS = ["Where is my order A-1042?",
             "My order B-2291 is delayed. Can I cancel it?"]
for q in [QUESTIONS[int(n) - 1] for n in sys.argv[1:]] or QUESTIONS:      # python run.py 2  runs question 2
    print("Q:", q)
    answer, steps, tokens = run_agent(q)
    show("A: ", answer)
    print(f"   ({steps} steps, {tokens} tokens)")

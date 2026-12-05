# Ask questions with tracing on: from the command line, or one per line from a .txt file.
# Each question becomes one trace: ask -> retrieve -> generate.
import sys
from tracing import setup
provider = setup()
from rag import ask

questions = open(sys.argv[1]).read().splitlines() if sys.argv[1].endswith(".txt") else sys.argv[1:]
for q in questions:
    a = ask(q)["answer"]
    if len(questions) <= 3: print(f"Q: {q}\n   A: {a}")
print(f"{len(questions)} traces written to traces.jsonl")
provider.shutdown()                                   # flush spans before exiting

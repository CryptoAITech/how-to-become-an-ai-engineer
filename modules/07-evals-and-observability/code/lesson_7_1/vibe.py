# A "vibe check": try a few questions by hand and see if the answers look right.
from rag import ask

QUESTIONS = ["how long pasword rest link valid??",          # a real user's typo that v1 refused
             "What does E-409 mean?",
             "How much does CarePlus cost for a laptop?"]

for version in ("v1", "v2"):
    print(f"--- {version}")
    for q in QUESTIONS:
        print(f"Q: {q}\n   A: {ask(q, version)['answer']}")

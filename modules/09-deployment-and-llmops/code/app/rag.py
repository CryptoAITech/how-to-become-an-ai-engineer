"""The Module 5/7 assistant (hybrid search, rerank, relevance gate, cited answer) with the model as a parameter."""
from hybrid import cs
from llm import generate
from rerank import search
from versions import VERSIONS

REFUSAL = "I can't find that in the Northwind help center."

def retrieve(question, version="v1"):
    hits = search(question)                                    # [(chunk index, score)], best first
    return [cs[i]["text"] for i, _ in hits], hits[0][1] >= VERSIONS[version]["min_score"]

def answer(question, client, api, model, version="v1", sources=None):
    if sources is None:
        sources, relevant = retrieve(question, version)
        if not relevant:                                       # nothing relevant: refuse, no model call
            return dict(answer=REFUSAL, source=None, sources=sources, model=None, tokens_in=0, tokens_out=0)
    numbered = "\n\n".join(f"[{n}] {t}" for n, t in enumerate(sources, 1))
    p, n_in, n_out = generate(client, api, model, VERSIONS[version]["rules"], f"{numbered}\n\nQuestion: {question}")
    return dict(answer=p.answer, source=p.source, sources=sources, model=model, tokens_in=n_in, tokens_out=n_out)

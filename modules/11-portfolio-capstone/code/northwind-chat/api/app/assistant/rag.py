"""Retrieval and the prompt. The model call itself streams from main.py."""
RULES = ("Answer in one or two sentences using only the numbered sources. "
         "If the sources do not contain the answer, the answer is: I don't know.")
REFUSAL = "I can't find that in the Northwind help center."
MIN_SCORE = 0.0                         # reranker score below this: refuse without calling the model

def retrieve(question):
    """Returns (sources, relevant). Imported lazily: loading the models takes a few seconds."""
    from .hybrid import cs
    from .rerank import search
    hits = search(question)             # [(chunk index, score)], best first
    sources = [dict(title=f"{cs[i]['doc']} / {cs[i]['section']}", text=cs[i]["text"]) for i, _ in hits]
    return sources, hits[0][1] >= MIN_SCORE

def prompt(question, sources):
    numbered = "\n\n".join(f"[{n}] {s['text']}" for n, s in enumerate(sources, 1))
    return f"{numbered}\n\nQuestion: {question}"

import re
from typing import Literal
from pydantic import BaseModel
from hybrid import cs
from nw import client, MODEL
from rerank import search

MIN_SCORE = 0.0      # best reranker score below this: nothing relevant was found, so refuse without calling the model
RULES = ("Answer in one or two sentences using only the numbered sources, and give the number of the source you used. "
         "If the sources do not contain the answer, the answer is: I don't know.")

class Cited(BaseModel):          # structured output: the citation is a field, not free text
    answer: str
    source: Literal[1, 2, 3]

def ask(question):
    hits = search(question)                                       # [(chunk index, score)], best first
    if hits[0][1] < MIN_SCORE:
        return dict(answer="I can't find that in the Northwind help center.", cited=[], check="refused (no relevant source)")
    sources = "\n\n".join(f"[{n}] {cs[i]['text']}" for n, (i, _) in enumerate(hits, 1))
    r = client.responses.parse(model=MODEL, instructions=RULES, input=f"{sources}\n\nQuestion: {question}", text_format=Cited)
    out = r.output_parsed
    return dict(answer=out.answer, cited=[cs[hits[out.source - 1][0]]["section"]],
                check=check(out.answer, [out.source], hits), usage=r.usage)

def check(text, cited, hits):
    """Cheap groundedness checks in code: real citations, and every number in the answer appears in a cited source."""
    if "I don't know" in text: return "refused by the model"
    if not cited: return "FAIL: no citation"
    if any(n < 1 or n > len(hits) for n in cited): return "FAIL: cites a source that doesn't exist"
    cited_text = " ".join(cs[hits[n - 1][0]]["text"] for n in cited)
    missing = [x for x in re.findall(r"\d+", text) if x not in cited_text]
    return f"FAIL: {missing} not in the cited sources" if missing else "ok"

if __name__ == "__main__":
    for q in ["How much does CarePlus cost for a laptop?", "How many days do Gold members have to return a laptop?",
              "How long do earbuds last with the case?", "Who is the CEO of Northwind?"]:
        a = ask(q)
        print(f"Q: {q}\n   A: {a['answer']}\n   cited: {a['cited']}   check: {a['check']}")

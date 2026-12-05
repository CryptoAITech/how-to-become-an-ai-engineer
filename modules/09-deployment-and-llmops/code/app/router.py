"""Model routing as a cascade: the small model answers first; cheap checks decide whether the large one should retry."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "evals"))
from checks import refused, ungrounded
from rag import REFUSAL, answer, retrieve

def escalate(out, question):
    """Why the small model's answer is not good enough (no extra model call), or None."""
    if refused(out["answer"]):
        return "refused, though a source looked relevant"
    if ungrounded(out["answer"], " ".join(out["sources"]) + question):
        return "a number that is not in the sources"
    return None

def route(question, small, large=None):
    sources, relevant = retrieve(question)
    if not relevant:                                            # the cheapest call is no call
        return dict(answer=REFUSAL, source=None, model=None, usage={}, escalated=None)
    out = answer(question, *small, sources=sources)
    usage = {out["model"]: (out["tokens_in"], out["tokens_out"])}
    why = escalate(out, question) if large else None
    if why:
        out = answer(question, *large, sources=sources)
        usage[out["model"]] = (out["tokens_in"], out["tokens_out"])
    return dict(answer=out["answer"], source=out["source"], model=out["model"], usage=usage, escalated=why,
                sources=sources)

"""Shared helpers for the ticket-routing task: data, parsing a reply into a queue, scoring."""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tickets"))
from queues import QUEUES, GUIDE

def load(name):
    return [json.loads(l) for l in open(os.path.join(HERE, "..", "tickets", name))]

def parse(reply):
    """First queue name in the reply, or None (an invalid answer)."""
    r = reply.lower().replace("tech support", "tech_support").replace("technical support", "tech_support")
    hits = [(m.start(), q) for q in QUEUES for m in [re.search(rf"\b{q}\b", r)] if m]
    return min(hits)[1] if hits else None

def score(rows):
    """rows: dicts with queue, pred, tokens, ms."""
    n = len(rows); ok = sum(r["pred"] == r["queue"] for r in rows)
    bad = sum(r["pred"] is None for r in rows)
    ms = sorted(r["ms"] for r in rows)
    return dict(n=n, correct=ok, acc=ok / n, invalid=bad, tokens=sum(r["tokens"] for r in rows) / n, p50=ms[n // 2])

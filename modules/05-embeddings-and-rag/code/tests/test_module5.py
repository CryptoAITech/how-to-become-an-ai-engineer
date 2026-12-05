"""Checks for the Module 5 code (offline: no LLM server, no database, no API key needed)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT] + [os.path.join(ROOT, d) for d in ("lesson_5_2", "lesson_5_5", "lesson_5_6", "lesson_5_7")]
from nw import chunks, docs
from chunkers import by_tokens, enc
from questions import IN_SCOPE, OUT_OF_SCOPE
import cited, app
n = 0
def check(cond, msg):
    global n; assert cond, msg; n += 1

cs = chunks()
check(len(cs) == 35 and all(c["text"].splitlines()[0] == f"{docs()[c['doc']].splitlines()[0][2:]} / {c['section']}" for c in cs), "35 heading chunks with a title prefix")
a, b = by_tokens("x", docs()["returns"])[:2]
check(enc.encode(a["text"])[-15:] == enc.encode(b["text"])[:15], "fixed chunks overlap by 15 tokens")
kb = " ".join(c["text"] for c in cs)
check(len(IN_SCOPE) == 18 and len(OUT_OF_SCOPE) == 4 and all(m in kb for _, m in IN_SCOPE), "every test answer exists in the KB")
i = [c["section"] for c in cited.cs].index("CarePlus protection")
check(cited.check("It costs $149.", [1], [(i, 5.0)]) == "ok", "number found in the cited source")
check(cited.check("It costs $199.", [1], [(i, 5.0)]).startswith("FAIL"), "number not in the cited source")
check(cited.check("It costs $149.", [], [(i, 5.0)]) == "FAIL: no citation", "missing citation")
check(cited.check("It costs $149.", [4], [(i, 5.0)]).startswith("FAIL: cites a source"), "citation out of range")
cited.search = lambda q: [(0, -5.0)]
check(cited.ask("anything")["check"].startswith("refused"), "low retrieval score refuses without calling the model")
app.ask = lambda q: dict(answer="x", usage=type("U", (), dict(input_tokens=1_000_000, output_tokens=0))())
check(app.ask_endpoint(app.Question(question="q"))["cost_usd"] == "0.100000", "cost uses the input price per 1M tokens")
print(f"{n} checks passed")

"""Checks for the Module 7 code (offline: no LLM server, no network, no API key needed)."""
import json, os, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, d) for d in ("evals", "lesson_7_4", "assistant")]
os.chdir(os.path.join(ROOT, "evals"))
from checks import check, has, refused, ungrounded
from judge import reference
from calibrate import stats
import calibrate
n = 0
def ok(cond, msg):
    global n; assert cond, msg; n += 1

cases = [json.loads(l) for l in open("cases.jsonl")]
ok(len(cases) == 60 and len({c["id"] for c in cases}) == 60, "60 cases with unique ids")
ok(all(c["expect"] for c in cases), "every case says what a good answer looks like")
ok(refused("I don't know.") and refused("I can't find that in the Northwind help center.") and not refused("Yes"), "refusal detection")
ok(has("No, it ships to the US", "no") and not has("I don't know", "no"), "phrases match whole words only")
ok(ungrounded("It costs $49.", "It costs $149.") == ["49"], "a number missing from the sources is flagged")
src = dict(sources=["E-409 means the billing address does not match the card."], source=1)
c = next(c for c in cases if c["question"] == "What does E-409 mean?")
ok(check(c, dict(src, answer="The billing address does not match the card."))[0], "a correct answer passes")
ok(not check(c, dict(src, answer="I don't know."))[0], "refusing an answerable question fails")
oos = next(c for c in cases if c["question"] == "Who is the CEO of Northwind?")
ok(not check(oos, dict(src, answer="Northwind's CEO is John Smith."))[0], "answering an out-of-scope question fails")
ok("does not know" in reference(oos["expect"]) and "says: 30 minutes" in reference(cases[0]["expect"]), "judge references")
calibrate.human = {("v", "a"): True, ("v", "b"): False}
ok(stats({("v", "a"): True, ("v", "b"): False})["kappa"] == 1.0, "kappa is 1 for perfect agreement")
ok(stats({("v", "a"): True, ("v", "b"): True})["kappa"] == 0.0, "kappa is 0 for a judge that passes everything")
labels = [json.loads(l) for l in open("labels.jsonl")]
ok(len(labels) == 120 and {l["label"] for l in labels} == {"pass", "fail"}, "120 hand labels")
base = json.load(open("baseline.json"))
ok(set(base) == {"real", "adversarial", "out_of_scope"}, "baseline has one score per category")
wf = open(os.path.join(ROOT, ".github/workflows/evals.yml")).read()
ok("pull_request" in wf and "secrets.OPENAI_API_KEY" in wf and "pytest -q tests/test_evals.py" in wf, "workflow gates pull requests")
import tracing
from opentelemetry import trace
path = os.path.join(tempfile.mkdtemp(), "t.jsonl")
prov = tracing.setup(path)
with trace.get_tracer("t").start_as_current_span("ask"):
    with trace.get_tracer("t").start_as_current_span("retrieve"): pass
prov.shutdown()
spans = [json.loads(l) for l in open(path)]
ok([s["name"] for s in spans] == ["retrieve", "ask"] and spans[0]["parent_id"] == spans[1]["context"]["span_id"], "spans nest and reach the file")
print(f"{n} checks passed")

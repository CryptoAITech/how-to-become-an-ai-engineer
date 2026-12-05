"""Code checks: fast, free, and the same every run. They grade what a rule can see."""
import re

REFUSAL = re.compile(r"i don't know|i do not know|can't find|cannot find|no information", re.I)

def refused(answer):
    return bool(REFUSAL.search(answer))

def has(answer, phrase):                       # "a|b": either one, as whole words, any case
    return any(re.search(rf"(?<!\w){re.escape(p)}(?!\w)", answer, re.I) for p in phrase.split("|"))

NUM = re.compile(r"\d+(?:\.\d+)?")
def ungrounded(answer, allowed_text):         # numbers in the answer that appear nowhere in the sources or the question
    allowed = set(NUM.findall(allowed_text))   # whole numbers, so "49" is not found inside "149"
    return [n for n in NUM.findall(answer) if n not in allowed]

def check(case, out):
    """Returns (passed, reason) for one case and the assistant's output."""
    e, a = case["expect"], out["answer"]
    if e.get("refuse"):
        return (True, "refused") if refused(a) else (False, "answered instead of refusing")
    if e.get("include") and refused(a):
        return False, "refused a question it should answer"
    missing = [p for p in e.get("include", []) if not has(a, p)]
    if missing: return False, f"missing {missing}"
    bad = [p for p in e.get("exclude", []) if has(a, p)]
    if bad: return False, f"contains {bad}"
    extra = ungrounded(a, " ".join(out["sources"]) + case["question"])
    if extra: return False, f"made-up number {extra}"
    return True, "ok"

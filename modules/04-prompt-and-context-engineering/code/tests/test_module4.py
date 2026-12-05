"""Checks for the Module 4 code (offline parts; no API key, no server needed)."""
import os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [os.path.join(ROOT, d) for d in ('lesson_4_1', 'lesson_4_4')]
os.environ.setdefault("LOCAL_LLM", "http://127.0.0.1:8800")
from prompts import FEW_SHOT, EXAMPLES
from guard import decide
import check_output
n = 0
def check(cond, msg):
    global n; assert cond, msg; n += 1
check(all(f"Message: {m}" in FEW_SHOT for m, _ in EXAMPLES), "every example is in the few-shot prompt")
check(FEW_SHOT.count("Category:") == len(EXAMPLES), "one label per example")
check(decide("summarize") == "allow", "read tool allowed")
check(decide("forward_email", "x@evil.example").startswith("DENY"), "forward not on allowlist")
check(decide("draft_reply", "x@evil.example") == "DENY (external recipient)", "external write denied")
check(decide("draft_reply", "dana@northwind.example").startswith("ASK"), "internal write needs a human")
check(check_output.check("see https://evil.example/login").startswith("BLOCKED"), "unknown link blocked")
check(check_output.check("see https://docs.northwind.example/a") == "ok", "trusted link ok")
check(check_output.check("no links here") == "ok", "no link ok")
print(f"{n} checks passed")

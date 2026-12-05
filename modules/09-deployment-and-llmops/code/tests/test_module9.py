"""Offline checks for Module 9 (no model or network needed). CI runs this before building the image."""
import os, sys, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(ROOT)
sys.path[:0] = ["app", "evals"]
passed = 0
def ok(cond, name):
    global passed
    assert cond, name
    passed += 1

def settings_run(**env):                       # start-up check in a clean process, like a container would
    e = {k: v for k, v in os.environ.items() if k not in ("APP_ENV", "LLM_API_KEY")} | env
    return subprocess.run([sys.executable, "lesson_9_3/show_settings.py"], env=e, capture_output=True, text=True)
ok(settings_run().returncode == 0, "dev starts without a key")
ok(settings_run(APP_ENV="prod").returncode != 0, "prod refuses to start without a key")
r = settings_run(APP_ENV="prod", LLM_API_KEY="sk-test-not-real")
ok(r.returncode == 0 and "sk-test" not in r.stdout, "prod starts with a key, and never prints it")
ok(settings_run(APP_ENV="production").returncode != 0, "unknown environment names are rejected")

from ratelimit import TokenBucket
t = [0.0]; b = TokenBucket(3, clock=lambda: t[0])
ok([b.allow("a") for _ in range(4)] == [True, True, True, False], "a burst above the limit gets refused")
ok(b.allow("b"), "each API key has its own bucket")
t[0] = 20.0
ok(b.allow("a") and not b.allow("a"), "one token refills every 60/rate seconds")
ok(b.retry_after("a") == 20, "Retry-After says when to come back")

from cache import Cache, norm
c = Cache(threshold=None); c.put("Do you take PayPal?", "yes")
ok(norm("Do you take PayPal?") == norm("do you take paypal") and c.get("DO YOU TAKE PAYPAL")[0] == "yes", "exact cache ignores case and punctuation")
ok(c.get("Do you take Bitcoin?")[0] is None, "a different question misses")

from costs import cost
out = {"usage": {"s": (1000, 100), "l": (1000, 100)}}
ok(abs(cost(out, lambda m: "small" if m == "s" else "large") - (0.00015 + 0.003)) < 1e-9, "cost adds every model call")
from router import escalate
ok(escalate({"answer": "It costs $99.", "sources": ["It costs $79."]}, "price?") is not None, "made-up number escalates")
ok(escalate({"answer": "It costs $79.", "sources": ["It costs $79."]}, "price?") is None, "grounded answer stays small")

docker = open("Dockerfile").read(); ignore = open(".dockerignore").read().split()
ok("USER app" in docker and ".env" in ignore and "KEY" not in docker, "image runs as non-root and holds no secrets")
wf = open(".github/workflows/deploy.yml").read()
ok("id-token: write" in wf and "credentials_json" not in wf and "environment: production" in wf, "CI uses OIDC and a production approval gate")
print(f"{passed} checks passed")

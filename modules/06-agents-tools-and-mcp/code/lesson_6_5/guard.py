import json, re, time, pathlib
from nw6 import client, MODEL, get_order, search_help

HERE = pathlib.Path(__file__).parent
def draft_email(to: str, subject: str, body: str) -> str:            # a WRITE action: saves a draft, never sends
    f = HERE / "drafts" / f"{int(time.time() * 1000)}.txt"; f.parent.mkdir(exist_ok=True)
    f.write_text(f"To: {to}\nSubject: {subject}\n\n{body}\n"); return json.dumps({"saved": f.name})

FUNCS = {"get_order": get_order, "search_help": search_help, "draft_email": draft_email}
ALLOWED = {"get_order", "search_help", "draft_email"}                  # 1. allowlist: nothing else runs
WRITES = {"draft_email"}                                               # 2. writes need a human yes
VALID = {"order_id": r"[A-C]-\d{4}", "to": r"[\w.]+@example\.com"}     # 3. validate arguments

def guarded(name, arguments, approve, trace):
    if name not in ALLOWED: return trace.fail("blocked", f"{name} is not on the allowlist")
    args = json.loads(arguments)
    for key, pattern in VALID.items():
        if key in args and not re.fullmatch(pattern, str(args[key])): return trace.fail("invalid", f"bad {key}: {args[key]}")
    if name in WRITES and not approve(name, args): return trace.fail("denied", f"human said no to {name}")
    for attempt in range(3):                                           # 4. retry flaky tools, then give up
        try: return FUNCS[name](**args)
        except Exception as e: err = str(e); time.sleep(0.5 * 2 ** attempt)
    return trace.fail("tool_error", err)

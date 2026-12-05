"""Checks for the Module 6 code (offline: no LLM server, no network, no API key needed)."""
import asyncio, json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT] + [os.path.join(ROOT, d) for d in ("lesson_6_1", "lesson_6_2", "lesson_6_5", "lesson_6_4", "lesson_6_6")]
from tools import TOOLS, FUNCS
from agent import act
import guard, tracelog, crypto_mcp, server as northwind
n = 0
def check(cond, msg):
    global n; assert cond, msg; n += 1

check({t["name"] for t in TOOLS} == set(FUNCS), "every tool schema has a Python function")
check("no tool named" in act("cancel_order", "{}"), "unknown tools come back as an error, not a crash")
check("error" in act("get_order", '{"wrong": 1}'), "bad arguments come back as an error")
check(json.loads(act("get_order", '{"order_id": "B-2291"}'))["status"] == "delayed", "get_order reads the database")

class T(tracelog.Trace):
    def save(self, result): return None
t = T("q"); drafts = lambda: len(list((guard.HERE / "drafts").glob("*.txt"))) if (guard.HERE / "drafts").exists() else 0
before = drafts()
check("allowlist" in guard.guarded("issue_refund", "{}", lambda *a: True, t), "tools off the allowlist never run")
check("bad to" in guard.guarded("draft_email", json.dumps({"to": "x@evil.com", "subject": "s", "body": "b"}), lambda *a: True, t), "invalid recipient is rejected before approval")
check("said no" in guard.guarded("draft_email", json.dumps({"to": "maya@example.com", "subject": "s", "body": "b"}), lambda *a: False, t), "a denied write does not run")
check(drafts() == before and [f["kind"] for f in t.data["failures"]] == ["blocked", "invalid", "denied"], "nothing was written, and all three failures were logged")

for bad in ("bitcoin; rm -rf /", "", ",".join(["btc"] * 11)):
    try: crypto_mcp.check_ids(bad); ok = False
    except Exception: ok = True
    check(ok, f"crypto server rejects {bad[:20]!r}")

async def tools_of(srv):
    from mcp import Client
    async with Client(srv) as c: return sorted(x.name for x in (await c.list_tools()).tools)
check(asyncio.run(tools_of(northwind.mcp)) == ["get_order", "list_orders", "search_help"], "Northwind MCP server exposes 3 tools")
check(asyncio.run(tools_of(crypto_mcp.mcp)) == ["get_price", "portfolio_value", "top_coins"], "crypto MCP server exposes 3 tools")
print(f"{n} checks passed")

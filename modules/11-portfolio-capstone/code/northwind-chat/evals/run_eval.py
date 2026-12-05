"""Run the 60 Module 7 cases through the whole app: real token, HTTP, SSE stream, Postgres, cost log.
usage: python evals/run_eval.py   (API on :8000, eval client secret in .env)"""
import json
import statistics
import subprocess
import sys
import time
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT / "api"), str(ROOT / "evals")]
from app.assistant.nw import chunks  # noqa: E402  (text of each source, for the made-up-number check)
from checks import check  # noqa: E402

API = "http://localhost:8000"
TEXT = {f"{c['doc']} / {c['section']}": c["text"] for c in chunks()}


def token():
    return subprocess.run([str(ROOT / "scripts/token.sh")], capture_output=True, text=True, check=True).stdout.strip()


def ask(client, tok, question):
    out, ev = dict(answer="", sources=[], done=None), None
    with client.stream("POST", f"{API}/chat", json={"question": question},
                       headers={"Authorization": f"Bearer {tok}"}) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if line.startswith("event: "):
                ev = line[7:]
            elif line.startswith("data: "):
                data = json.loads(line[6:])
                if ev == "token":
                    out["answer"] += data
                elif ev == "sources":
                    out["sources"] = [TEXT[t] for t in data]
                elif ev == "done":
                    out["done"] = data
    return out


def pct(xs, p):
    xs = sorted(xs)
    return xs[min(len(xs) - 1, round(p / 100 * (len(xs) - 1)))]


cases = [json.loads(line) for line in open(ROOT / "evals/cases.jsonl")]
rows, tok, t_tok = [], token(), time.time()
with httpx.Client(timeout=120) as client:
    for case in cases:
        if time.time() - t_tok > 240:                       # access tokens last 5 minutes: refresh early
            tok, t_tok = token(), time.time()
        out = ask(client, tok, case["question"])
        ok, why = check(case, out)
        rows.append(dict(id=case["id"], type=case["type"], passed=ok, why=why, **out["done"]))
        print(f"{case['id']:8} {'PASS' if ok else 'FAIL'}  {why}")

answered = [r for r in rows if r["first_token_ms"] is not None]
summary = dict(
    cases=len(rows), passed=sum(r["passed"] for r in rows),
    by_type={t: f"{sum(r['passed'] for r in rows if r['type'] == t)}/{sum(r['type'] == t for r in rows)}"
             for t in dict.fromkeys(r["type"] for r in rows)},
    refused_without_model_call=len(rows) - len(answered),
    first_token_ms_p50=pct([r["first_token_ms"] for r in answered], 50),
    first_token_ms_p95=pct([r["first_token_ms"] for r in answered], 95),
    total_ms_p50=pct([r["total_ms"] for r in rows], 50), total_ms_p95=pct([r["total_ms"] for r in rows], 95),
    cost_per_request_usd=statistics.mean(r["cost_usd"] for r in rows),
)
summary["cost_per_1000_requests_usd"] = round(summary["cost_per_request_usd"] * 1000, 4)
(ROOT / "evals/_runs").mkdir(exist_ok=True)
json.dump(rows, open(ROOT / "evals/_runs/rows.json", "w"), indent=1)
json.dump(summary, open(ROOT / "evals/results.json", "w"), indent=1)
print(json.dumps(summary, indent=1))

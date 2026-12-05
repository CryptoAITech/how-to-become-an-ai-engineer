"""Observability: one JSON log line per request, and Prometheus metrics at /metrics."""
import hashlib, json, time
from prometheus_client import Counter, Histogram

REQUESTS = Counter("app_requests_total", "Requests by HTTP status", ["status"])
LATENCY = Histogram("app_request_seconds", "Request latency", buckets=(.01, .1, .5, 1, 2, 4, 8, 16, 32))
TOKENS = Counter("app_tokens_total", "Model tokens", ["model", "kind"])
COST = Counter("app_cost_usd_total", "Model cost in USD")
CACHE = Counter("app_cache_total", "Cache lookups", ["result"])

def qhash(q): return hashlib.sha256(q.encode()).hexdigest()[:12]   # log a fingerprint, not the user's text

def record(status, seconds, out, cached, usd):
    REQUESTS.labels(str(status)).inc(); LATENCY.observe(seconds); COST.inc(usd)
    if out is not None:
        CACHE.labels("hit" if cached else "miss").inc()
        if not cached:
            for model, (n_in, n_out) in out.get("usage", {}).items():
                TOKENS.labels(model, "input").inc(n_in); TOKENS.labels(model, "output").inc(n_out)

def log(**fields):
    print(json.dumps({"ts": time.strftime("%Y-%m-%dT%H:%M:%S"), **fields}), flush=True)

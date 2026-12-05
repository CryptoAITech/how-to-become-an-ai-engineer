"""The Northwind assistant as a web service: rate limit, cache, routed model call, logs and metrics."""
import time, uuid
from settings import load
S = load()                                                     # bad settings stop the app here, before anything loads
from fastapi import FastAPI, Header, HTTPException, Response
from openai import APIConnectionError, APIStatusError, APITimeoutError
from prometheus_client import CONTENT_TYPE_LATEST, generate_latest
from pydantic import BaseModel
import obs
from cache import Cache
from costs import cost
from llm import client
from ratelimit import TokenBucket
from router import route

SMALL = (client(S.llm_base_url, S.llm_api_key), S.llm_api, S.model_small)
LARGE = (client(S.large_base_url, S.llm_api_key), S.llm_api, S.model_large) if S.large_base_url else None
size_of = lambda m: "large" if m == S.model_large else "small"
LIMIT, CACHE = TokenBucket(S.rate_per_min), Cache(S.cache_ttl_s)
app = FastAPI(title="Northwind help assistant")

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question, x_api_key: str = Header("anonymous")):
    rid, t0, status, out, cached = uuid.uuid4().hex[:8], time.perf_counter(), 200, None, None
    try:
        if not LIMIT.allow(x_api_key):
            status = 429
            raise HTTPException(429, "Too many requests", {"Retry-After": str(LIMIT.retry_after(x_api_key))})
        out, cached = CACHE.get(q.question)
        if out is None:
            try:
                out = route(q.question, SMALL, LARGE)
            except (APIConnectionError, APITimeoutError, APIStatusError):
                status = 503
                raise HTTPException(503, "The model is unavailable. Please try again.")
            CACHE.put(q.question, out)
        return dict(answer=out["answer"], source=out["source"], model=out["model"], cached=cached, request_id=rid)
    finally:
        sec = time.perf_counter() - t0
        usd = cost(out, size_of) if out is not None and not cached else 0.0
        obs.record(status, sec, out, cached, usd)
        obs.log(request_id=rid, env=S.env, status=status, ms=round(sec * 1000), q=obs.qhash(q.question),
                model=out and out["model"], cached=cached, escalated=out and out.get("escalated"),
                tokens={m: sum(t) for m, t in (out or {}).get("usage", {}).items()} if not cached else {},
                cost_usd=round(usd, 6))

@app.get("/health")                                            # liveness: the process is up
def health():
    return {"status": "ok", "env": S.env}

@app.get("/ready")                                             # readiness: the model server answers
def ready():
    try:
        SMALL[0].models.list()
    except APIStatusError:
        pass                                                   # it answered (even a 404 means it is up)
    except (APIConnectionError, APITimeoutError):
        raise HTTPException(503, "model server unreachable")
    return {"status": "ready"}

@app.get("/metrics")
def metrics():
    return Response(generate_latest(), media_type=CONTENT_TYPE_LATEST)

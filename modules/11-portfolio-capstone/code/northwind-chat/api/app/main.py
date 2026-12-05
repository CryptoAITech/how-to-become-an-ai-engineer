"""Northwind Chat API: sign-in, streaming chat (SSE), per-user usage limits and cost per request.
Run: uvicorn app.main:create_app --factory --port 8000"""
import asyncio
import json
import logging
import time
from collections.abc import AsyncIterable
from typing import Annotated

import anyio
import jwt
from fastapi import Depends, FastAPI, HTTPException, Request
from fastapi.concurrency import run_in_threadpool
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from fastapi.sse import EventSourceResponse, ServerSentEvent
from pydantic import BaseModel, Field

from . import llm, usage
from .assistant import rag
from .auth import User, Verifier
from .costs import cost_usd
from .settings import load

log = logging.getLogger("northwind")
logging.basicConfig(level=logging.INFO, format="%(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
bearer = HTTPBearer(auto_error=False)


class Ask(BaseModel):
    question: str = Field(min_length=1, max_length=500)


def current_user(request: Request, creds: Annotated[HTTPAuthorizationCredentials | None, Depends(bearer)]) -> User:
    if creds is None:
        raise HTTPException(401, "sign in first", headers={"WWW-Authenticate": "Bearer"})
    try:
        return request.app.state.verify(creds.credentials)
    except jwt.PyJWTError as e:
        log.info(json.dumps({"event": "auth_failed", "reason": str(e)}))
        raise HTTPException(401, "invalid token", headers={"WWW-Authenticate": "Bearer"}) from None


def claim(request: Request, user: Annotated[User, Depends(current_user)]):
    """Runs before the stream starts, so an over-limit user gets a plain 429, not a broken stream."""
    try:
        rid, u = usage.reserve(request.app.state.settings.database_url, user)
    except usage.LimitReached as e:
        raise HTTPException(429, f"daily limit reached on the {e.usage.plan} plan",
                            headers={"Retry-After": str(e.retry_after)}) from None
    return rid, u


def create_app(settings=None, verify=None, retrieve=None, llm_client=None):
    s = settings or load()
    app = FastAPI(title="Northwind Chat API")
    app.state.settings = s
    app.state.verify = verify or Verifier(s.issuer, s.audience, jwks_url=s.jwks_url)
    app.state.retrieve = retrieve or rag.retrieve
    app.state.llm = llm_client or llm.client(s.llm_base_url, s.llm_api_key)
    app.add_middleware(CORSMiddleware, allow_origins=[s.web_origin], allow_methods=["GET", "POST"],
                       allow_headers=["Authorization", "Content-Type"], expose_headers=["Retry-After"])
    usage.init(s.database_url)
    if retrieve is None:
        rag.retrieve("warm up")                                  # load the search models before the first user

    @app.get("/health")
    def health():
        return {"status": "ok"}

    @app.get("/me/usage")
    def my_usage(user: Annotated[User, Depends(current_user)]):
        return usage.today(s.database_url, user).__dict__

    @app.post("/chat", response_class=EventSourceResponse)
    async def chat(body: Ask, slot: Annotated[tuple, Depends(claim)]) -> AsyncIterable[ServerSentEvent]:
        rid, u = slot
        t0 = time.perf_counter()
        model, n_in, n_out, first_ms, status = None, 0, 0, None, "error"
        try:
            sources, relevant = await run_in_threadpool(app.state.retrieve, body.question)
            if not relevant:                                   # refuse without paying for a model call
                yield ServerSentEvent(event="sources", data=[])
                yield ServerSentEvent(event="token", data=rag.REFUSAL)
            else:
                yield ServerSentEvent(event="sources", data=[x["title"] for x in sources])
                model = s.llm_model
                async for piece in llm.stream_answer(app.state.llm, model, rag.RULES,
                                                     rag.prompt(body.question, sources)):
                    if "delta" in piece:
                        first_ms = first_ms or round((time.perf_counter() - t0) * 1000)
                        yield ServerSentEvent(event="token", data=piece["delta"])
                    else:
                        n_in, n_out = piece["usage"]
            status = "ok"
        except asyncio.CancelledError:                         # the user closed the tab mid-answer
            status = "cancelled"
            raise
        except Exception:
            log.exception("chat failed")
            yield ServerSentEvent(event="error", data="Something went wrong. Please try again.")
        finally:
            total_ms = round((time.perf_counter() - t0) * 1000)
            cost = cost_usd(model, n_in, n_out)
            with anyio.CancelScope(shield=True):               # record the cost even if the client left
                await run_in_threadpool(usage.finish, s.database_url, rid, status, model, n_in, n_out,
                                        cost, first_ms, total_ms)
            log.info(json.dumps({"event": "chat", "request": rid, "status": status, "tokens_in": n_in,
                                 "tokens_out": n_out, "cost_usd": round(cost, 8), "first_token_ms": first_ms,
                                 "total_ms": total_ms}))
        if status == "ok":
            yield ServerSentEvent(event="done", data={
                "tokens_in": n_in, "tokens_out": n_out, "cost_usd": round(cost, 8), "first_token_ms": first_ms,
                "total_ms": total_ms, "requests_left": u.requests_limit - u.requests_used})

    return app

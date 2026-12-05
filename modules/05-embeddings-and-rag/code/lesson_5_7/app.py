import time
from fastapi import FastAPI
from pydantic import BaseModel
from cited import ask                      # lessons 5.5 and 5.6: hybrid search, rerank, refuse, cite, check

PRICE_IN, PRICE_OUT = 0.10, 0.50           # USD per 1M tokens: gpt-6-luna list price read 2026-12-04 (lesson 3.2)
app = FastAPI(title="Northwind help assistant")

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_endpoint(q: Question):
    t = time.perf_counter()
    a = ask(q.question)
    u = a.pop("usage", None)                                    # None when we refused before calling the model
    tokens_in, tokens_out = (u.input_tokens, u.output_tokens) if u else (0, 0)
    return dict(**a, latency_ms=round((time.perf_counter() - t) * 1000), tokens_in=tokens_in, tokens_out=tokens_out,
                cost_usd=f"{(tokens_in * PRICE_IN + tokens_out * PRICE_OUT) / 1e6:.6f}")

@app.get("/health")
def health():
    return {"status": "ok"}

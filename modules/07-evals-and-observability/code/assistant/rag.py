"""The Project 1 help-center assistant from Module 5 (hybrid search, rerank, cited answer),
with the version (prompt and relevance gate) as a parameter so we can compare versions, and OpenTelemetry spans
(no-ops until a tracer provider is set up; see lesson_7_4)."""
import time
from typing import Literal
from opentelemetry import trace
from pydantic import BaseModel
from hybrid import cs
from nw import client, MODEL
from rerank import search
from versions import VERSIONS

tracer = trace.get_tracer("northwind.assistant")
REFUSAL = "I can't find that in the Northwind help center."

class Cited(BaseModel):          # structured output: the citation is a field, not free text
    answer: str
    source: Literal[1, 2, 3]

def ask(question, version="v1"):
    v = VERSIONS[version]
    with tracer.start_as_current_span("ask") as span:
        span.set_attribute("input.question", question); span.set_attribute("app.version", version)
        t0 = time.perf_counter()
        with tracer.start_as_current_span("retrieve") as s:
            hits = search(question)                                   # [(chunk index, score)], best first
            s.set_attribute("retrieval.top_score", round(hits[0][1], 2))
            s.set_attribute("retrieval.sections", [cs[i]["section"] for i, _ in hits])
        sources = [cs[i]["text"] for i, _ in hits]
        if hits[0][1] < v["min_score"]:                         # nothing relevant: refuse without calling the model
            out = dict(answer=REFUSAL, source=None, sources=sources, gate="refused (no relevant source)")
        else:
            with tracer.start_as_current_span("generate") as s:
                numbered = "\n\n".join(f"[{n}] {t}" for n, t in enumerate(sources, 1))
                r = client.responses.parse(model=MODEL, instructions=v["rules"],
                                           input=f"{numbered}\n\nQuestion: {question}", text_format=Cited)
                s.set_attribute("gen_ai.request.model", MODEL)
                s.set_attribute("gen_ai.usage.input_tokens", r.usage.input_tokens)
                s.set_attribute("gen_ai.usage.output_tokens", r.usage.output_tokens)
            p = r.output_parsed
            out = dict(answer=p.answer, source=p.source, sources=sources, gate="answered")
        out["ms"] = round((time.perf_counter() - t0) * 1000)
        span.set_attribute("output.answer", out["answer"])
        return out

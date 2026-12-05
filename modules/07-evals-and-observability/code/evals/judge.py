"""LLM-as-judge: a second model grades each answered question against a written rubric.
Refusals are graded by the code checks; the judge only sees answers that state something.
Local stand-ins: "small" is the same 0.5B model that wrote the answers (port 8800);
"big" is Qwen2.5-1.5B-Instruct (port 8801). Real use: a stronger hosted model."""
import os
from typing import Literal
from openai import OpenAI
from pydantic import BaseModel

JUDGES = {"small": OpenAI(base_url=os.environ.get("JUDGE_SMALL", "http://127.0.0.1:8800") + "/v1", api_key="local"),
          "big":   OpenAI(base_url=os.environ.get("JUDGE_BIG", "http://127.0.0.1:8801") + "/v1", api_key="local")}

RUBRIC = """You grade one answer from a store's help-center assistant.
PASS only if all of these are true:
1. Every fact in the answer is stated in the sources.
2. The answer actually answers the question that was asked, all of its parts.
3. The question is something the sources cover.
Otherwise FAIL."""

class Verdict(BaseModel):
    verdict: Literal["PASS", "FAIL"]               # constrained: the judge can only pick one of these two words

def reference(expect):                             # the case's expected behavior, written out for the judge
    if expect.get("refuse"): return "The sources do not cover this. The correct answer says it does not know."
    parts = [f"A correct answer says: {' or '.join(p.split('|'))}." for p in expect.get("include", [])]
    parts += [f"A correct answer must not claim: {p}." for p in expect.get("exclude", [])]
    return " ".join(parts)

def judge(row, case, model="big", with_reference=False):
    sources = "\n\n".join(f"[{n}] {t}" for n, t in enumerate(row["sources"], 1))
    prompt = f"Sources:\n{sources}\n\nQuestion: {row['question']}\n\nAnswer: {row['answer']}"
    if with_reference: prompt += f"\n\nReference: {reference(case['expect'])}"
    r = JUDGES[model].responses.parse(model="judge", instructions=RUBRIC, input=prompt, text_format=Verdict)
    return r.output_parsed.verdict == "PASS"

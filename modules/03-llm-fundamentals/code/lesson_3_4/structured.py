import os
from typing import Literal
from openai import OpenAI
from pydantic import BaseModel, ValidationError

class Reply(BaseModel):
    answer: str
    confidence: Literal["low", "medium", "high"]

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
q = "What does API stand for?"

# 1) prompt only: ask nicely for JSON, then validate
raw = client.responses.create(model="qwen2.5-0.5b-instruct", input=q,
    instructions='Reply with raw JSON only, like {"answer": "...", "confidence": "high"}').output_text
try:
    print("prompt only:", Reply.model_validate_json(raw))
except ValidationError as e:
    print("prompt only: FAILED -", e.errors()[0]["msg"], "| got:", raw[-30:])

# 2) structured outputs: the server only allows output that fits the schema
r = client.responses.parse(model="qwen2.5-0.5b-instruct", input=q, text_format=Reply)
print("structured: ", r.output_parsed)

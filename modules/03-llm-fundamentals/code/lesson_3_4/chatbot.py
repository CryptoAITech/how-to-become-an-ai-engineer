import os, sys
from typing import Literal
from openai import OpenAI
from pydantic import BaseModel

class Reply(BaseModel):
    answer: str
    confidence: Literal["low", "medium", "high"]

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
history = [{"role": "system", "content": "You are a helpful tutor. Keep answers short."}]

for line in sys.stdin:                      # one question per line
    history.append({"role": "user", "content": line.strip()})
    r = client.responses.parse(model="qwen2.5-0.5b-instruct", input=history, text_format=Reply)
    reply = r.output_parsed                 # already a validated Reply object
    history.append({"role": "assistant", "content": r.output_text})
    print(f"you: {line.strip()}\nbot: {reply.model_dump_json()}")

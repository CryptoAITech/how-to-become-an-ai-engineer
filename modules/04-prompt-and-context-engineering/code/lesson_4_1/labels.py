from typing import Literal
from pydantic import BaseModel
from support import client, MODEL, TESTS
from prompts import FEW_SHOT

class Label(BaseModel):
    category: Literal["billing", "bug", "account", "other"]

got = [client.responses.parse(model=MODEL, instructions=FEW_SHOT, input=msg, text_format=Label).output_parsed.category
       for msg, _ in TESTS]
score = sum(g == want for g, (_, want) in zip(got, TESTS))
print(f"few-shot + schema {score}/{len(TESTS)} correct")
for g, (msg, want) in zip(got, TESTS):
    if g != want: print(f"   wanted {want:8} got {g!r}   ({msg})")

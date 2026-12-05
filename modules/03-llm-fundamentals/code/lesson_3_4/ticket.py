from typing import Literal
from pydantic import BaseModel, Field

class Ticket(BaseModel):
    category: Literal["billing", "bug", "account", "other"]
    priority: Literal["low", "medium", "high"]
    summary: str = Field(max_length=80)

if __name__ == "__main__":
    schema = Ticket.model_json_schema()   # a JSON Schema, made from the class
    for name, rule in schema["properties"].items():
        print(name, rule)
    print("required:", schema["required"])

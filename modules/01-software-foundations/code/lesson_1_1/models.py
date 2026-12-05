from pydantic import BaseModel, Field, ValidationError


class ChatRequest(BaseModel):
    prompt: str = Field(min_length=1)
    temperature: float = Field(default=0.7, ge=0, le=2)
    max_tokens: int = 256


ok = ChatRequest(prompt="Explain RAG", temperature="0.2")
print(ok)
print(ok.model_dump_json())

try:
    ChatRequest(prompt="", temperature=5)
except ValidationError as e:
    print(e.error_count(), "validation errors")
    for err in e.errors():
        print("-", err["loc"][0], ":", err["msg"])

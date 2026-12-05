import json, os
from openai import OpenAI
from pydantic import ValidationError
from ticket import Ticket

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
SCHEMA = json.dumps(Ticket.model_json_schema())
email = "Hi, I was charged twice for my December invoice. Please fix this today!"

def extract(text, tries=3):
    prompt = f"Return only JSON that matches this schema:\n{SCHEMA}\n\nEmail: {text}"
    for attempt in range(1, tries + 1):
        out = client.responses.create(model="qwen2.5-0.5b-instruct", input=prompt).output_text
        try:
            return Ticket.model_validate_json(out)
        except ValidationError as e:
            print(f"attempt {attempt} failed: {e.errors()[0]['msg']}")
            prompt += f"\n\nThat was invalid: {e.errors()[0]['msg']}. Reply with raw JSON only."
    raise RuntimeError("no valid JSON after retries")

if __name__ == "__main__":
    print(extract(email))

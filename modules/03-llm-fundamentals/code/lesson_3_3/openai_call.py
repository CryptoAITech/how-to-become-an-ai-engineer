import os
from openai import OpenAI

# Real use: client = OpenAI()   (reads OPENAI_API_KEY)
client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")

response = client.responses.create(
    model="qwen2.5-0.5b-instruct",  # real use: "gpt-6.2-sol"
    instructions="You are a concise tutor.",
    input="In under 15 words, what is a token in a language model?",
)
print(response.output_text)
print("tokens in/out:", response.usage.input_tokens, response.usage.output_tokens)

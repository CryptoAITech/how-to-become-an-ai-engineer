import os, time
from openai import OpenAI

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
start = time.perf_counter(); first = None

stream = client.responses.create(
    model="qwen2.5-0.5b-instruct",
    input="Name three things people build with LLM APIs. One short line each.",
    max_output_tokens=60,
    stream=True,
)
for event in stream:
    if event.type == "response.output_text.delta":
        first = first or time.perf_counter()
        print(event.delta, end="", flush=True)
print(f"\nfirst text after {first - start:.2f}s, done after {time.perf_counter() - start:.2f}s")

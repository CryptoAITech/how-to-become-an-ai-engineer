import os
from openai import OpenAI

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
history = []  # the API remembers nothing: we keep the conversation

def ask(text):
    history.append({"role": "user", "content": text})
    r = client.responses.create(model="qwen2.5-0.5b-instruct", instructions="Reply in one short sentence.",
                               input=history, max_output_tokens=40)
    history.append({"role": "assistant", "content": r.output_text})
    print(f"> {text}\n{r.output_text}   [{r.usage.input_tokens} tokens in]")

ask("My name is Sam and I'm learning AI engineering.")
ask("What's my name?")

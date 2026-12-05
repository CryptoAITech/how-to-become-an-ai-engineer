import os
import anthropic

# Real use: client = anthropic.Anthropic()   (reads ANTHROPIC_API_KEY)
client = anthropic.Anthropic(base_url=os.environ["LOCAL_LLM"], api_key="local")

message = client.messages.create(
    model="qwen2.5-0.5b-instruct",  # real use: "claude-sonnet-5-5"
    max_tokens=100,
    system="You are a concise tutor.",
    messages=[{"role": "user", "content": "In under 15 words, what is a token in a language model?"}],
)
print(message.content[0].text)
print("stop:", message.stop_reason, "| tokens out:", message.usage.output_tokens)

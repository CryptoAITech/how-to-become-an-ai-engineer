import os
from google import genai

# Real use: client = genai.Client()   (reads GEMINI_API_KEY)
client = genai.Client(api_key="local", http_options={"base_url": os.environ["LOCAL_LLM"]})

interaction = client.interactions.create(
    model="qwen2.5-0.5b-instruct",  # real use: "gemini-4-hydrogen"
    system_instruction="You are a concise tutor.",
    input="In under 15 words, what is a token in a language model?",
)
print(interaction.output_text)
print("tokens out:", interaction.usage.total_output_tokens)

import os
from openai import OpenAI

client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")  # real use: OpenAI()
MODEL = "qwen2.5-0.5b-instruct"                                                # real use: a real model name

TESTS = [("I was charged twice for my plan this month.", "billing"),
         ("The app crashes when I upload a photo.", "bug"),
         ("How do I change the email on my account?", "account"),
         ("Can I get a refund for last month?", "billing"),
         ("The export button does nothing.", "bug"),
         ("I forgot my password and can't log in.", "account"),
         ("Do you have a dark mode?", "other"),
         ("Your invoice shows the wrong company name.", "billing")]

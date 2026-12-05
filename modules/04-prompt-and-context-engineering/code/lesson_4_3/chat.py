import os
from openai import OpenAI
client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")
MODEL = "qwen2.5-0.5b-instruct"

def ask(messages, system="Answer in one short sentence.", max_tokens=60):
    r = client.responses.create(model=MODEL, instructions=system, input=messages, max_output_tokens=max_tokens)
    return r.output_text, r.usage.input_tokens

TURNS = [("user", "Hi, I'm Priya. I'm building a recipe app in Python."),
         ("assistant", "Nice to meet you, Priya! A recipe app is a great project."),
         ("user", "I want to store recipes in SQLite."),
         ("assistant", "SQLite is a good fit: simple, file-based and built into Python."),
         ("user", "What's a good name for the table?"),
         ("assistant", "Call it recipes, with columns id, title and ingredients."),
         ("user", "Should I add a column for cooking time?"),
         ("assistant", "Yes, add cook_minutes as an integer.")]
HISTORY = [{"role": r, "content": t} for r, t in TURNS]
QUESTION = {"role": "user", "content": "What's my name, and what database am I using?"}

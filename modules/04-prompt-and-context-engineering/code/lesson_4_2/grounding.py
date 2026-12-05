import os
from openai import OpenAI
client = OpenAI(base_url=os.environ["LOCAL_LLM"] + "/v1", api_key="local")

RULES = "Answer in one short sentence using only the documents. If the answer is not in them, say you don't know."
doc = open("docs/returns.txt").read()

def ask(question, with_docs):
    if not with_docs:
        r = client.responses.create(model="qwen2.5-0.5b-instruct", instructions="Answer in one short sentence.", input=question)
    else:
        prompt = f"<documents>\n{doc}\n</documents>\n\nQuestion: {question}"   # docs first, question last
        r = client.responses.create(model="qwen2.5-0.5b-instruct", instructions=RULES, input=prompt)
    print(f"[{'with docs' if with_docs else 'no docs  '}] {r.output_text}  ({r.usage.input_tokens} tokens in)")

ask("How many days do I have to return a laptop to Northwind Electronics?", with_docs=False)
ask("How many days do I have to return a laptop to Northwind Electronics?", with_docs=True)
ask("Does Northwind ship to Canada?", with_docs=True)

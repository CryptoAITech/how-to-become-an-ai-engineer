import re
from nw6 import client, MODEL, get_order, search_help, show

def answer(question):                            # the plan is written in code: always the same three steps
    ids = re.findall(r"[A-C]-\d{4}", question.upper())
    order = get_order(ids[0]) if ids else "no order id given"
    policy = search_help(question)
    r = client.responses.create(model=MODEL, input=f"Order: {order}\nPolicy: {policy}\n\nQuestion: {question}",
        instructions="Answer the customer in two sentences, using only the order and policy given.")
    return r.output_text, r.usage.total_tokens

text, tokens = answer("Order B-2291 is late. What are my options?")
show("A: ", text)
print(f"   (1 model call, {tokens} tokens)")

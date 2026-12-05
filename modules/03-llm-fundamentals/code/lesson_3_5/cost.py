import tiktoken
from prices import PRICES

enc = tiktoken.get_encoding("o200k_base")
system = open("system_prompt.txt").read()
docs = open("retrieved_docs.txt").read()           # RAG context, about 5 articles
question = "How do I get back into my account if I lost access to my email?"

n_in = len(enc.encode(system + docs + question))   # input tokens per request
n_out = 300                                        # cap with max_output_tokens
per_month = 2_000 * 30                             # 2,000 requests a day

print(f"input {n_in} + output {n_out} tokens per request, {per_month:,} requests/month")
for model in ["gpt-6-luna", "gemini-4-hydrogen", "claude-sonnet-5-5", "gpt-6.2-astra"]:
    i, o = PRICES[model]
    per_req = (n_in * i + n_out * o) / 1_000_000
    print(f"{model:18} ${per_req:.5f} per request  ${per_req * per_month:9,.2f} per month")

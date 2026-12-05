from prices import PRICES

N = 60_000                      # requests per month
SYS, CTX, OUT = 145, 513, 300   # tokens, measured in cost.py: system, docs + question, answer

def monthly(model, sys_tok=SYS, out_tok=OUT, cached_price=None):
    i, o = PRICES[model]
    sys_cost = sys_tok * (cached_price if cached_price is not None else i)
    return N * (sys_cost + CTX * i + out_tok * o) / 1_000_000

print(f"baseline, gpt-6.2-sol:        ${monthly('gpt-6.2-sol'):8,.2f}")
print(f"cap answers at 150 tokens:    ${monthly('gpt-6.2-sol', out_tok=150):8,.2f}")
print(f"cache the system prompt:      ${monthly('gpt-6.2-sol', cached_price=0.10):8,.2f}")
print(f"smaller model, gpt-6-luna:    ${monthly('gpt-6-luna'):8,.2f}")

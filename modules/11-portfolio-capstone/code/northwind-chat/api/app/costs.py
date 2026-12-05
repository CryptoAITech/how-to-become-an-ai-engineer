"""Cost per request from token counts. The local stand-in model is priced as gpt-6-luna,
at the list prices read in Module 3, lesson 3.5 (USD per 1M tokens, 2026-12-04)."""
PRICES = {"gpt-6-luna": (0.10, 0.50)}          # (input, output)


def cost_usd(model, tokens_in, tokens_out):
    if model is None:                          # refused before any model call: free
        return 0.0
    p_in, p_out = PRICES[model]
    return (tokens_in * p_in + tokens_out * p_out) / 1_000_000

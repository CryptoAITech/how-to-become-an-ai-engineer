"""Cost per request from token counts. The local models are priced as if they were real hosted models:
small = gpt-6-luna, large = gpt-6.2-sol, at the list prices read in lesson 3.5 (USD per 1M tokens, 2026-12-04)."""
PRICES = {"small": (0.10, 0.50), "large": (2.00, 10.00)}

def cost(out, size_of):
    """out: the answer dict with per-model token counts; size_of: model name -> 'small' or 'large'."""
    usd = 0.0
    for model, (n_in, n_out) in out.get("usage", {}).items():
        p_in, p_out = PRICES[size_of(model)]
        usd += (n_in * p_in + n_out * p_out) / 1e6
    return usd

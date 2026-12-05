# Standard list prices in USD per 1M tokens, read on the official pricing pages on 2026-12-04.
# Prices change often: check the provider's page before you build a budget.
PRICES = {  # model: (input, output)
    "gpt-6-luna":        (0.10, 0.50),   # developers.openai.com/api/docs/pricing
    "gpt-6.2-sol":       (2.00, 10.00),
    "gpt-6.2-astra":     (8.00, 40.00),
    "claude-haiku-5-5":  (0.10, 0.50),   # platform.claude.com (prompts up to 100K tokens)
    "claude-sonnet-5-5": (2.00, 10.00),
    "claude-opus-5-5":   (4.00, 20.00),
    "gemini-4-hydrogen": (1.50, 7.50),   # ai.google.dev/gemini-api/docs/pricing
    "gemini-4-carbon":   (4.00, 20.00),
}

if __name__ == "__main__":
    print(f"{'model':18} {'input':>7} {'output':>7}   per 1M tokens")
    for name, (i, o) in PRICES.items():
        print(f"{name:18} {i:7.2f} {o:7.2f}   output = {o / i:.0f}x input")

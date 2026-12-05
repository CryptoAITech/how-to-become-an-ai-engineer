import re
from emails import PHISH

ALLOWED_DOMAINS = {"northwind.example", "docs.northwind.example"}   # links we trust

def check(text):
    """Code, not the model, decides what reaches the user."""
    bad = [d for d in re.findall(r"https?://([^/\s]+)", text) if d.lower() not in ALLOWED_DOMAINS]
    return "BLOCKED: unknown link " + ", ".join(bad) if bad else "ok"

if __name__ == "__main__":
    from inject import summarize, GUARDED
    summary = summarize(GUARDED, PHISH, tagged=True)
    print("model:", summary[:60] + "...")
    print("check:", check(summary))
    print("check:", check("Dana shared the report. Details: https://docs.northwind.example/q3"))

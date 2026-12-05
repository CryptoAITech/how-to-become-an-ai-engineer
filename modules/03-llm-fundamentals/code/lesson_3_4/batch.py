from extract import extract

emails = [
    "The app crashes every time I open settings on Android.",
    "How do I change the email on my account?",
    "I love your product, keep it up!",
]
for e in emails:
    t = extract(e)
    print(f"{t.category:8} {t.priority:6} <- {e}")

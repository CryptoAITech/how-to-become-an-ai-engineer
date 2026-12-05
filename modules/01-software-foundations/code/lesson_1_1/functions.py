def count_words(text: str) -> int:
    """Return how many words are in text."""
    return len(text.split())


def shorten(text: str, max_words: int = 5) -> str:
    words = text.split()
    if len(words) <= max_words:
        return text
    return " ".join(words[:max_words]) + "..."


notes = ["Python is the glue of AI apps", "Keep keys out of your code"]
for note in notes:
    print(count_words(note), "|", shorten(note, 4))

lengths = [count_words(n) for n in notes]
print("total words:", sum(lengths))

import csv
from pathlib import Path

rows = [{"question": "What is RAG?", "label": "concept"},
        {"question": "How do I call an API?", "label": "howto"}]
path = Path("data/questions.csv")
with path.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["question", "label"])
    writer.writeheader()
    writer.writerows(rows)

with path.open(encoding="utf-8") as f:
    for row in csv.DictReader(f):
        print(row["label"], "->", row["question"])

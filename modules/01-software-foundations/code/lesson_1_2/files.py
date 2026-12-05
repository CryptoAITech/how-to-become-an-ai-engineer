from pathlib import Path
import json

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

notes_file = data_dir / "notes.txt"
notes_file.write_text("first note\nsecond note\n", encoding="utf-8")
for line in notes_file.read_text(encoding="utf-8").splitlines():
    print("note:", line)

record = {"id": 1, "title": "RAG basics", "tags": ["ai", "search"], "done": False}
json_file = data_dir / "record.json"
json_file.write_text(json.dumps(record, indent=2), encoding="utf-8")

loaded = json.loads(json_file.read_text(encoding="utf-8"))
print(loaded["title"], loaded["tags"], loaded["done"])

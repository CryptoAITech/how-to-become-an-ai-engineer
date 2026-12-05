import json
from pathlib import Path

chats = [{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello!"}]
path = Path("data/chats.jsonl")
with path.open("w", encoding="utf-8") as f:
    for chat in chats:
        f.write(json.dumps(chat) + "\n")      # one JSON object per line

with path.open(encoding="utf-8") as f:
    for line in f:
        msg = json.loads(line)
        print(msg["role"], ":", msg["content"])

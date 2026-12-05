# What is in the eval set: cases per type and per tag.
import json
from collections import Counter
cases = [json.loads(l) for l in open("cases.jsonl")]
print(f"{len(cases)} cases:", dict(Counter(c["type"] for c in cases)))
print("tags:", dict(Counter(t for c in cases for t in c["tags"]).most_common()))
print("example:", json.dumps(cases[28]))

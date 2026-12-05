"""Compare two eval runs case by case: what the change fixed and what it broke."""
import json, sys
a, b = sys.argv[1], sys.argv[2]
old = {r["id"]: r for r in map(json.loads, open(f"runs/{a}.jsonl"))}
new = {r["id"]: r for r in map(json.loads, open(f"runs/{b}.jsonl"))}
for label, want in (("fixed", True), ("broke", False)):
    ids = [i for i in new if new[i]["passed"] == want and old[i]["passed"] != want]
    print(f"{label} by {b}: {len(ids)}")
    for i in ids: print(f"  {i}  {new[i]['question'][:40]:<40}  {b}: {new[i]['answer'][:34]}")

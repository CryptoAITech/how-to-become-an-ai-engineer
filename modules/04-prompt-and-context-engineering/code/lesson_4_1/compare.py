from support import client, MODEL, TESTS
from prompts import VAGUE, CLEAR, FEW_SHOT

def label(system, message):
    r = client.responses.create(model=MODEL, instructions=system, input=message, max_output_tokens=10)
    return r.output_text.strip().lower().rstrip(".")

for name, system in [("vague", VAGUE), ("clear", CLEAR), ("few-shot", FEW_SHOT)]:
    got = [label(system, msg) for msg, _ in TESTS]
    score = sum(g == want for g, (_, want) in zip(got, TESTS))
    print(f"{name:9} {score}/{len(TESTS)} correct")
    for g, (msg, want) in [x for x in zip(got, TESTS) if x[0] != x[1][1]][:2]:
        print(f"   wanted {want:8} got {g[:44]!r}")

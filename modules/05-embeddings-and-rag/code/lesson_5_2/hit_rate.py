from chunkers import STRATEGIES
from nw import embed
from questions import IN_SCOPE

qvecs = embed([q for q, _ in IN_SCOPE])
for name, make in STRATEGIES.items():
    cs = make()
    scores = qvecs @ embed([c["text"] for c in cs]).T          # every question against every chunk
    top1 = top3 = 0
    for (q, must_contain), row in zip(IN_SCOPE, scores):
        order = row.argsort()[::-1]                           # best chunk first
        top1 += must_contain in cs[order[0]]["text"]
        top3 += any(must_contain in cs[i]["text"] for i in order[:3])
    print(f"{name:17} hit@1 {top1:2}/{len(IN_SCOPE)}   hit@3 {top3:2}/{len(IN_SCOPE)}")

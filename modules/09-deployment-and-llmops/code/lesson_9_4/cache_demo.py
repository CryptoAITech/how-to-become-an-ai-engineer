# Replay 40 real-looking requests through the cache at different settings. Each line is "intent|question":
# a hit is only correct if the cached answer was for the same intent.
import sys; sys.path.insert(0, "app")
from cache import Cache
traffic = [l.strip().split("|") for l in open("lesson_9_4/traffic.txt") if l.strip()]
print(f"{len(traffic)} requests, {len({i for i, _ in traffic})} different questions")
print(f"{'cache':<16}{'model calls':>12}{'hits':>6}{'wrong answers':>15}")
for name, threshold in [("exact only", None), ("semantic 0.97", 0.97), ("semantic 0.95", 0.95), ("semantic 0.90", 0.90),
                        ("semantic 0.85", 0.85)]:
    cache, calls, hits, wrong = Cache(threshold=threshold), 0, 0, []
    for intent, q in traffic:
        value, kind = cache.get(q)
        if value is None:
            calls += 1; cache.put(q, (intent, q))              # store which question produced the answer
        else:
            hits += 1
            if value[0] != intent: wrong.append((q, value[1], kind))
    print(f"{name:<16}{calls:>12}{hits:>6}{len(wrong):>15}")
for q, cached_q, kind in wrong:                                # the dangerous ones (at 0.85)
    print(f"  similarity {kind.split()[1]}: {q!r}\n     got the answer to {cached_q!r}")

import statistics, httpx
from questions import IN_SCOPE, OUT_OF_SCOPE
from rerank import search, texts

API = "http://127.0.0.1:8000/ask"
hits = sum(any(m in texts[i] for i, _ in search(q)) for q, m in IN_SCOPE)      # retrieval: right chunk in the top 3?

res = {q: httpx.post(API, json={"question": q}, timeout=120).json() for q in [q for q, _ in IN_SCOPE] + OUT_OF_SCOPE}
answered = [r for q, r in res.items() if q not in OUT_OF_SCOPE and not r["check"].startswith("refused")]
refused_out = sum(res[q]["check"].startswith("refused") for q in OUT_OF_SCOPE)
lat = sorted(r["latency_ms"] for r in res.values())

print(f"retrieval hit rate @3   {hits}/{len(IN_SCOPE)}")
print(f"answered (in scope)     {len(answered)}/{len(IN_SCOPE)}")
print(f"groundedness check ok   {sum(r['check'] == 'ok' for r in answered)}/{len(answered)}")
print(f"refused (out of scope)  {refused_out}/{len(OUT_OF_SCOPE)}")
print(f"latency p50 / p95       {lat[len(lat) // 2]} ms / {lat[int(len(lat) * 0.95) - 1]} ms   (local CPU model)")
print(f"cost per query          ${statistics.mean(float(r['cost_usd']) for r in res.values()):.6f}   (at gpt-6-luna prices)")

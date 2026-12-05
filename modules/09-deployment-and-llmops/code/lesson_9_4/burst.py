# Send a burst of requests with two API keys and show what the rate limiter does.
import httpx
q = {"question": "How do I pair my earbuds?"}
for key, n in [("alice", 7), ("bob", 2)]:
    for i in range(n):
        r = httpx.post("http://127.0.0.1:8080/ask", json=q, headers={"X-API-Key": key}, timeout=60)
        extra = f"  Retry-After: {r.headers['retry-after']} s" if r.status_code == 429 else ""
        print(f"{key:<6} request {i + 1}: {r.status_code}{extra}")

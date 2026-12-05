import time

import httpx


def get_with_retry(url: str, tries: int = 3) -> httpx.Response:
    for attempt in range(1, tries + 1):
        try:
            r = httpx.get(url, timeout=2)
            if r.status_code < 500:
                return r
            print("attempt", attempt, "server error", r.status_code)
        except httpx.TransportError as e:
            print("attempt", attempt, "failed:", type(e).__name__)
        time.sleep(0.5 * 2 ** attempt)
    raise RuntimeError(f"gave up after {tries} tries")


r = get_with_retry("https://api.github.com/repos/fastapi/no-such-repo-xyz")
print("status:", r.status_code)
try:
    r.raise_for_status()
except httpx.HTTPStatusError as e:
    print("error:", e.response.status_code, e.response.json()["message"])

try:
    get_with_retry("http://10.255.255.1/")  # an address that never answers
except RuntimeError as e:
    print(e)

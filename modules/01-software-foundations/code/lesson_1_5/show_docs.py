import httpx

spec = httpx.get("http://localhost:8000/openapi.json", timeout=5).json()
print(spec["info"])
print(list(spec["paths"]))

import httpx

payload = {"prompt": "Explain RAG", "max_tokens": 50}
headers = {"Authorization": "Bearer demo-token"}

r = httpx.post("https://httpbin.org/post", json=payload, headers=headers, timeout=10)
print(r.status_code)
echo = r.json()
print("server got json:", echo["json"])
print("server got auth:", echo["headers"]["Authorization"])

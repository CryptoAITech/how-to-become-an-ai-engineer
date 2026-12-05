import requests

url = "https://api.github.com/repos/fastapi/fastapi"
resp = requests.get(url, timeout=10)

print(resp.status_code, resp.headers["content-type"])
data = resp.json()
print(data["full_name"], "|", data["language"], "|", data["stargazers_count"], "stars")

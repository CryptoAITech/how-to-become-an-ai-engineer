import httpx

params = {"q": "rag language:python", "sort": "stars", "per_page": 3}

with httpx.Client(timeout=10) as client:
    r = client.get("https://api.github.com/search/repositories", params=params)
    r.raise_for_status()
    print("final URL:", r.url)
    for repo in r.json()["items"]:
        print(f'{repo["stargazers_count"]:>7}  {repo["full_name"]}')

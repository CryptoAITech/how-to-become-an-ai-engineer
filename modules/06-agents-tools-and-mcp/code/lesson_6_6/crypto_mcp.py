"""Project 4: an MCP server for a real API (CoinGecko's free public endpoints, no key)."""
import json, re, time, pathlib, urllib.error, urllib.parse, urllib.request
from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ToolError    # its message is shown to the client

API, CACHE, TTL = "https://api.coingecko.com/api/v3", {}, 60
mcp = MCPServer("crypto", log_level="ERROR")

def fetch(path, **params):                       # cache, back off on rate limits, turn failures into messages
    url = f"{API}/{path}?{urllib.parse.urlencode(params)}"
    if url in CACHE and time.time() - CACHE[url][0] < TTL: return CACHE[url][1]
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "course-demo"}), timeout=10) as r:
                data = json.load(r); CACHE[url] = (time.time(), data); return data
        except urllib.error.HTTPError as e:
            if e.code != 429: raise ToolError(f"CoinGecko error {e.code}")
            time.sleep(float(e.headers.get("Retry-After") or 2 ** attempt))            # rate limited: wait, retry
    raise ToolError("CoinGecko rate limit: try again in a minute")

def check_ids(coins):                            # validate input before it reaches the API
    ids = [c.strip().lower() for c in coins.split(",")]
    if not 1 <= len(ids) <= 10 or not all(re.fullmatch(r"[a-z0-9-]{2,40}", i) for i in ids):
        raise ToolError("coins must be 1-10 CoinGecko ids, like bitcoin,ethereum")
    return ids

@mcp.tool()
def get_price(coins: str, currency: str = "usd") -> str:
    """Current price for 1-10 coins (comma-separated CoinGecko ids, e.g. bitcoin,ethereum)."""
    ids = check_ids(coins)
    data = fetch("simple/price", ids=",".join(ids), vs_currencies=currency.lower())
    missing = [i for i in ids if i not in data]
    return json.dumps({"prices": data, "unknown": missing})

@mcp.tool()
def top_coins(n: int = 5) -> str:
    """The n largest coins by market cap (n from 1 to 20)."""
    if not 1 <= n <= 20: raise ToolError("n must be between 1 and 20")
    rows = fetch("coins/markets", vs_currency="usd", order="market_cap_desc", per_page=n, page=1)
    return json.dumps([{"id": r["id"], "price": r["current_price"], "change_24h_pct": round(r["price_change_percentage_24h"] or 0, 2)} for r in rows])

@mcp.tool()
def portfolio_value() -> str:
    """Value in USD of the holdings in portfolio.json."""
    held = json.loads((pathlib.Path(__file__).parent / "portfolio.json").read_text())
    prices = fetch("simple/price", ids=",".join(held), vs_currencies="usd")
    rows = {c: round(q * prices[c]["usd"], 2) for c, q in held.items()}
    return json.dumps({"holdings_usd": rows, "total_usd": round(sum(rows.values()), 2)})

if __name__ == "__main__":
    mcp.run()

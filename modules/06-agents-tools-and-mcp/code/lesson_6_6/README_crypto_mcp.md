# crypto MCP server (Project 4 reference)

An MCP server for a real API: CoinGecko's free public endpoints (no key). Transport: stdio.

## Tools
| Tool | Arguments | Returns |
|---|---|---|
| `get_price` | `coins` (1 to 10 comma-separated CoinGecko ids, e.g. `bitcoin,ethereum`), `currency` (default `usd`) | JSON `{"prices": {...}, "unknown": [ids CoinGecko did not know]}` |
| `top_coins` | `n` (1 to 20, default 5) | JSON list of `{id, price, change_24h_pct}` by market cap |
| `portfolio_value` | none | JSON with USD value per holding in `portfolio.json` and the total |

## Errors and rate limits
- Input is validated before any request: bad ids or counts raise a `ToolError` whose message the client can read (other exceptions are masked by the SDK).
- Responses are cached for 60 seconds, so repeat questions do not hit the API.
- HTTP 429 (rate limited): wait for the `Retry-After` header (or 1, 2, 4 seconds), retry up to 3 times, then report "try again in a minute".
- Any other HTTP error becomes a `ToolError` with the status code.

## Run and connect
```bash
python crypto_client.py          # a tiny client: lists the tools, calls them, shows a rejected input
claude mcp add --transport stdio crypto -- "$PWD/../.venv/bin/python" "$PWD/crypto_mcp.py"     # Claude Code (untested here, check the docs)
```
Cursor: add the same command and path under `mcpServers` in `.cursor/mcp.json` (see `../.cursor/mcp.json`).

## Notes
- Prices are live. The demo recorded for the video (`../_outputs/s66_crypto.json`) is a snapshot, not a quote.
- Read-only by design: there is no tool that trades or moves money.
- Free CoinGecko limits change; check their docs. For heavier use, get a (free) demo key and send it in a header.

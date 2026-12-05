# Northwind Chat

A help-center chat app with sign-in. Answers stream in as they are written, show their sources, and every request is metered for usage and cost.

![Demo: sign in, ask two questions, one out-of-scope refusal](docs/demo.gif)

**Stack:** React (Vite) · FastAPI · Keycloak (OIDC) · Postgres · Server-Sent Events · Docker · GitHub Actions

**Runs:** locally with `docker compose up`. Cloud Run deploy script in `deploy/` (Project 5 of the course; not deployed in the recording).

## What it does
- **Sign-in** with any OIDC provider (Keycloak in dev). The browser uses Authorization Code + PKCE; the API checks each token's signature, issuer, audience and expiry.
- **Streaming answers** over Server-Sent Events: sources first, then the text as it's written, then the usage.
- **Usage limits** per user and per day (requests and tokens), checked and claimed in one Postgres transaction. Over the limit: `429` with `Retry-After`.
- **Cost per request**, logged and shown: tokens times the model's price. Out-of-scope questions are refused before any model call, for $0.

## Architecture
```mermaid
flowchart LR
  B["Browser (React)"] -->|"1 sign in (PKCE)"| K["Keycloak (OIDC)"]
  B -->|"2 POST /chat + access token"| A["FastAPI"]
  A -->|"check token (JWKS)"| K
  A -->|"claim a request, log cost"| P[("Postgres")]
  A -->|"hybrid search + rerank"| S["Help-center index"]
  A -->|"stream"| M["LLM (OpenAI-compatible)"]
  A -->|"3 SSE: sources, tokens, done"| B
```

## Results (60-case eval set, through the whole app)
| Metric | Value |
|---|---|
| Passed | **39 / 60** (real 16/24, adversarial 11/18, out-of-scope 12/18) |
| First token, p50 / p95 | 287 ms / 358 ms |
| Full answer, p50 / p95 | 700 ms / 2,256 ms |
| Cost per request | $0.000021 (about $0.021 per 1,000) |
| Refused before any model call | 21 / 60 |

CPU box, 0.5B local model priced as gpt-6-luna ($0.10 in / $0.50 out per 1M tokens). Re-run: `python evals/run_eval.py`.

## What I'd do next
1. **Refusals:** 6 out-of-scope questions got an answer. Tune the relevance gate on those cases and keep them in CI.
2. **Quality:** try the larger model; in the course's routing test it passed 50/60 at about 20x the cost.
3. **Scale:** a connection pool and an async Postgres driver, then a load test.
4. **Ship:** deploy with a hosted auth provider, a budget alert and max-instances (`deploy/DEPLOY.md`).

## Run it
```bash
cp .env.example .env               # fill in local passwords; never commit .env
docker compose --env-file .env up  # web on :5173, API on :8000, Keycloak on :8080
cd api && pytest -q                # set TEST_DATABASE_URL to a throwaway Postgres
cd ../web && npm ci && npm test
```

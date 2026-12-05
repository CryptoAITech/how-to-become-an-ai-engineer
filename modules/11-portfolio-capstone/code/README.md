# Module 11 code: portfolio capstone (Project 5, Northwind Chat)

Everything shown in the videos ran locally on the machine used to record the course on 2026-12-05. No accounts were created,
nothing was pushed to GitHub and nothing was deployed.

## What is here
- `northwind-chat/`: the capstone, a git repo (local commits only, author "Course Demo"):
  - `api/`: FastAPI app. `auth.py` checks OIDC access tokens (RS256, audience, issuer, expiry) against the
    provider's JWKS; `main.py` streams answers over Server-Sent Events (`fastapi.sse`); `usage.py` checks and
    claims per-user daily limits in one Postgres transaction (`SELECT ... FOR UPDATE`); `costs.py` prices tokens.
    `tests/`: 12 tests with a fake signing key, fake JWKS and fake model.
  - `web/`: React + Vite front end; `auth.js` (oidc-client-ts, Authorization Code + PKCE), `sse.js`
    (fetch + stream reader, because `EventSource` can't send an Authorization header), `sse.test.js`.
  - `keycloak/northwind-realm.json`: a local Keycloak realm (users `ana`, `ben`; an eval client).
  - `e2e/demo.cjs`: drives a real Chrome through sign-in and chat, records the demo GIF; `e2e/NOTES.md`: the bug it caught.
  - `evals/`: the 60-case eval set run through the whole stack (sign-in, limits, streaming), `results.json`.
  - `compose.yaml`, `.github/workflows/ci.yml`, `deploy/cloudrun.sh` + `deploy/DEPLOY.md`, Dockerfiles.
  - `README.md` (the one lesson 11.2 is about), `docs/demo.gif`, `LICENSE`, `.env.example`.
- `lesson_11_2/render_md.cjs`: local GitHub-style Markdown preview (Mermaid included) used for the README shots.
- `lesson_11_3/`: `profile/README.md` (profile README template), `portfolio/` (projects.json + `make_site.py`
  → `public/index.html`), `repo.json` + `check_repo.py` (13 portfolio checks).
- `run_demos.py`: runs every terminal demo shown in the videos and saves the real output in `_outputs/`.
- `docs/SOURCES.md` (dated links), `docs/raw/` (doc copies).

## What was NOT run (honest notes)
- Keycloak ran in dev mode (`start-dev`). Dev mode is not for production.
- The model is the Module 9 local stand-in (Qwen2.5-0.5B-Instruct behind an OpenAI-compatible Responses API),
  priced as gpt-6-luna ($0.10 in / $0.50 out per 1M tokens) so the cost numbers have a realistic shape.
- Both Docker images were built, and each was started on its own and answered (API health + one chat; web page served).
  `docker compose up` for the full stack was **not** run; the services ran as local processes instead.
- The GitHub Actions workflow passed `actionlint` but was **not** run on GitHub. `deploy/cloudrun.sh` passed
  `bash -n` but was **not** run. No cloud project was used.
- The GitHub profile, pinned repos and portfolio site are local renders, not real GitHub pages.
  Names and links are placeholders ("Your Name", "your-username"). Only Project 5's numbers are measured;
  the other project cards list what each README should show, not invented numbers.
- If Docker needs `sudo` on your machine, `run_demos.py` hides that behind a `docker` shell function. Remove the wrapper if your Docker does not need sudo.

## Run it
```bash
cd northwind-chat
cp .env.example .env               # fill in local passwords; never commit .env
docker compose --env-file .env up  # web :5173, API :8000, Keycloak :8080
cd api && pytest -q                # set TEST_DATABASE_URL to a throwaway Postgres
cd ../web && npm ci && npm test
```

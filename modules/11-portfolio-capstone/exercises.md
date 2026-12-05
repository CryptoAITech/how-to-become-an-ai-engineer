# Module 11 exercises

Setup is in `code/README.md`; the app is `code/northwind-chat/`. Everything in the video ran locally: Keycloak in dev mode, a small local model priced as gpt-6-luna, no accounts, nothing pushed or deployed. `docker compose up`, the CI workflow and the Cloud Run script were written and checked but not run. When you deploy your own version, use your own accounts, set a budget alert first, and never commit `.env`.

## 11.1 Project 5: full-stack AI app
Run Northwind Chat locally (`docker compose --env-file .env up`), sign in as both demo users, and hit Ben's trial limit. Then add one feature: a `/me/history` endpoint that returns the signed-in user's last 10 requests (status, tokens, cost), with a test that proves one user can't see another's rows.
*Done when:* `pytest -q` passes with your new test, the 429 still arrives before any stream starts, and your endpoint returns 401 without a token.

## 11.2 READMEs that get interviews
Pick one of your own course projects and rewrite its README to the checklist: one-line pitch, a demo GIF of the real app at real speed, a Mermaid architecture diagram, a results table from a command you can re-run, cost per request, and three specific "what I'd do next" items tied to numbers.
*Done when:* `python code/lesson_11_3/check_repo.py <your repo> <your repo.json>` prints all checks passed, and a friend can say what the project does and how good it is after reading only the top screen.

## 11.3 Portfolio site and GitHub profile
Fill in `code/lesson_11_3/profile/README.md` and `portfolio/projects.json` with your real projects and only numbers you measured. Build the page with `make_site.py`, and choose up to six repos to pin.
*Done when:* every card links to a repo whose README backs up its proof points, no placeholder ("Your Name", "your-username") is left, and `detect-secrets scan` finds nothing in any pinned repo.

## Stretch: ship it
Deploy your version to a public URL on the Module 9 setup (`deploy/DEPLOY.md`): production-mode auth or a hosted provider, your real redirect URIs, a real model with its price in `costs.py`, `--max-instances` and a budget alert.
*Done when:* the public URL signs you in, streams an answer, shows its cost, enforces the limit, and CI is green on the commit you deployed.

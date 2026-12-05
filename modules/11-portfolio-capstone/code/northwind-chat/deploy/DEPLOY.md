# Deploying Project 5 (written from the docs; NOT run in the course recording)

`cloudrun.sh` reuses the Module 9 setup: images in Artifact Registry, Cloud Run services, secrets in Secret Manager, plus Cloud SQL for Postgres.

Before a public URL, change three things the local demo gets away with:
1. **Auth provider.** Keycloak `start-dev` has insecure defaults (Keycloak docs). Either run Keycloak in production mode (`start`, TLS, a real hostname, its own Postgres) or use a hosted OIDC provider. The API only needs `OIDC_ISSUER` and `OIDC_AUDIENCE`; the web app only needs the issuer and its client ID.
2. **Redirect URIs.** Register the real web URL (https) in the provider and set `WEB_ORIGIN` to it, so CORS and sign-in redirects match.
3. **Model.** Point `LLM_BASE_URL` / `LLM_MODEL` at a real provider and add its price to `api/app/costs.py`, so the cost per request stays true.

Set a budget alert and `--max-instances` before sharing the link.

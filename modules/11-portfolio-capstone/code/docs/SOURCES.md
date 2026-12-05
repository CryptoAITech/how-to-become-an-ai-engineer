# Module 11 sources (all read 2026-12-05; text copies in docs/raw/)

| Topic | Source | Fact used |
|---|---|---|
| FastAPI SSE | https://fastapi.tiangolo.com/tutorial/server-sent-events/ (raw/fastapi_sse.txt) | `EventSourceResponse` + `ServerSentEvent` in `fastapi.sse`, added in FastAPI 0.135.0; yield from the path operation; works with POST |
| Browser SSE | https://developer.mozilla.org/en-US/docs/Web/API/EventSource/EventSource (raw/mdn_eventsource.txt) | the `EventSource` constructor only takes `withCredentials`: no custom headers, GET only, so a bearer token needs `fetch` + a stream reader |
| Keycloak | https://www.keycloak.org/getting-started/getting-started-docker , https://www.keycloak.org/server/containers , https://www.keycloak.org/server/importExport | `quay.io/keycloak/keycloak:26.8.2 start-dev`; dev mode has insecure defaults, never for production; `--import-realm` from /opt/keycloak/data/import |
| Keycloak version | quay.io tag history (26.8.2 tagged 2026-11-19; image digest sha256:7e66a96e…) | version pinned in the demo |
| oidc-client-ts | https://github.com/authts/oidc-client-ts (raw/oidc_client_ts.txt) | browser OIDC client; Authorization Code grant with PKCE |
| PyJWT | https://pyjwt.readthedocs.io/en/stable/usage.html | `PyJWKClient` fetches signing keys from a JWKS URL; `decode(..., algorithms=[...], audience=..., issuer=...)` |
| Vite | https://vite.dev/config/build-options | `build.outDir` sets the output folder |
| GitHub profile README | https://docs.github.com/en/account-and-profile/how-tos/profile-customization/managing-your-profile-readme | repo named exactly like the username, public, README.md in the root |
| Pinned repos | https://docs.github.com/en/account-and-profile/how-tos/profile-customization/pinning-items-to-your-profile ; profile reference | pin up to six repositories and gists combined; pinned replaces "Popular repositories" |
| Topics | https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics | lowercase letters, numbers, hyphens; 50 characters or less; no more than 20 topics |
| GitHub Pages | https://docs.github.com/en/pages/quickstart | repo `username.github.io`; available for public repos on GitHub Free |
| Mermaid in Markdown | https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/creating-diagrams | GitHub renders ```mermaid blocks in Markdown files |
| What hiring managers check | InfoWorld, Nov 2 2026: https://www.infoworld.com/article/4242723/are-ai-certifications-still-worth-it-what-changed-in-2026.html | WGU Workforce Decoded 2026: 41% look at hands-on AI experience vs 34% certifications; Resume Genius 2026 (1,000 US hiring managers): only 15% prefer certifications or courses as proof of AI skill |
| Portfolio project spec | HANDOFF 1.6 / 3.5 (GreatOffer.ai, landedjobs, AI/TLDR guides) | Project 5 spec; every README gets a demo GIF, architecture diagram, eval numbers, cost per request, "what I'd do next" |
| Prices used for cost | Module 3 lesson 3.5 list prices (read 2026-12-04), as in Module 9 `costs.py` | local model priced as gpt-6-luna: $0.10 in / $0.50 out per 1M tokens |
| GitHub Actions versions | github.com/actions/{checkout,setup-python,setup-node}/releases/latest (2026-12-05) | checkout v7.0.1, setup-python v7.1.0, setup-node v7.2.0 |

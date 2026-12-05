# Module 11 quiz: Portfolio capstone

12 questions. Answers at the bottom.

1. Why does the browser in Project 5 use the Authorization Code flow with PKCE, and what does the API receive instead of a password?
2. Our `Verifier` passes `algorithms=["RS256"]`, `audience`, `issuer` and `require: [exp, iss, aud, sub]` to `jwt.decode`. Name one attack or mistake that each of the first three settings blocks.
3. In the compose file, the API's `OIDC_ISSUER` is `http://localhost:8080/...` but `OIDC_JWKS_URL` is `http://auth:8080/...`. Why two different URLs?
4. Multiple choice. Why does the front end read the stream with `fetch` instead of the browser's `EventSource`?
   - A. `EventSource` is not supported in Chrome
   - B. `EventSource` can't send an `Authorization` header (and only does GET)
   - C. `fetch` is faster for SSE
   - D. FastAPI only supports `fetch`
5. List the three kinds of events `/chat` sends, in order, and what the user sees for each.
6. Two requests from the same user arrive at the same moment with 9 of 10 requests used. Explain how `SELECT ... FOR UPDATE OF u` plus inserting the request row inside `reserve()` stops the user from getting 11.
7. Why does the usage claim run as a FastAPI dependency (`claim`) rather than inside the streaming generator?
8. An out-of-scope question was refused. How many tokens, what cost, and what first-token time were logged, and why?
9. The API tests and the SSE parser tests all passed, but the page went blank after the first answer. What was the cause, and what is the lesson for your test suite?
10. Name the five things the course asks every portfolio README to include, and what each one proves to a reviewer.
11. Our eval result is 39/60 with a 0.5B local model. Why publish it anyway, and what context must sit next to the number?
12. Multiple choice. Which is *not* a GitHub rule from the docs we read on Dec 5, 2026?
    - A. You can pin up to six repositories and gists
    - B. Topics use lowercase letters, numbers and hyphens, up to 50 characters, up to 20 per repo
    - C. A profile README lives in a public repo named exactly like your username
    - D. Pinned repos must have at least one star

---

## Answers

1. A browser can't keep a client secret, so it uses the code flow with PKCE (a one-time code verifier proves the same browser started and finished the sign-in). The provider (Keycloak) owns the passwords; the API only gets a short-lived access token and verifies it on every request.
2. `RS256` only: blocks `alg: none` and HS256 tokens forged with a shared secret. `audience`: blocks a genuine token issued for a different app. `issuer`: blocks tokens from another provider or realm. (`require` makes sure expiry, issuer, audience and user ID are present at all.)
3. The tokens say the issuer the browser used (`localhost:8080`), so the issuer check must match that; but inside the compose network the API reaches Keycloak by its service name `auth`, so it fetches the public keys from there.
4. B.
5. `sources` (the help-center articles, shown first as chips), `token` (pieces of the answer, appended as they arrive), `done` (token counts, cost, first-token time, requests left, shown under the answer). An `error` event is sent instead if something fails.
6. The row lock makes the second transaction wait until the first commits. The first counts 9, inserts its request row (the claim) and commits; the second then counts 10 and raises `LimitReached`. The check and the claim are one transaction, so they can't interleave.
7. So an over-limit user gets a plain `429` with `Retry-After` before the stream starts, instead of a 200 stream that breaks halfway.
8. 0 tokens, $0, no first-token time: the relevance gate refused before any model call, and `cost_usd` returns 0 when no model was called.
9. `useEffect(() => end.current?.scrollIntoView(), [messages])` returned `scrollIntoView()`'s value, which is a Promise in Chrome 156, and React called it as a clean-up function. Fix: braces, so the effect returns nothing. Keep at least one end-to-end script that drives a real browser through the main flow.
10. Demo GIF (it exists and works), architecture diagram (you can design a system), eval numbers (you measure quality), cost per request (you think about the bill), what I'd do next (you know the weak spots).
11. A measured number with its setup is more credible than a vague claim, and the weak spots become interview material. Next to it: the eval set (60 cases, by type), the model and hardware (0.5B on a CPU, priced as gpt-6-luna), and how to re-run it.
12. D.

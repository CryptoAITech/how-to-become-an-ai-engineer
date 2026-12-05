# Module 9 quiz: Deployment, LLMOps and cloud

12 questions. Answers at the bottom.

1. What goes into a container image for an AI app like the Northwind assistant? Name four things.
2. Why does the Dockerfile install packages and download the models *before* copying the app code?
3. Name two things the `.dockerignore` keeps out of the image, and why one of them matters for security.
4. In `compose.yaml`, how does the API find the model server, and why is only the API given a published port?
5. Multiple choice. Which cloud service names are current in December 2026?
   - A. Azure AI Studio and Vertex AI
   - B. Microsoft Foundry and Gemini Enterprise Agent Platform
   - C. Azure AI Foundry and Vertex AI Agent Builder
   - D. Amazon SageMaker Foundry and Google AI Studio Enterprise
6. Cloud Run tells your container which port to listen on. How does our image handle that, and how did we test it without a cloud account?
7. What does `load()` in `settings.py` do when `APP_ENV=prod` and no `LLM_API_KEY` is set, and why is that better than failing on the first request?
8. The workflow has `id-token: write` and no stored cloud key. Explain in two sentences how it gets permission to deploy.
9. Why does the production job deploy the image staging tested instead of rebuilding it? What makes a human approve it?
10. In the cache demo, what went wrong at a similarity threshold of 0.95, and what did we change in the app because of it?
11. Small only passed 39/60, large only 50/60, and the cascade 41/60 at $0.054 per 1,000 requests. Why did the cascade recover so little of the gap, and what would you improve first?
12. Multiple choice. During the load test, the error rate alert fired at 42.5%. Which change would *not* help users during a model outage?
    - A. Serving cached answers
    - B. Returning a fast 503 with a clear message instead of hanging
    - C. Raising the alert threshold to 50%
    - D. Falling back to a second model server

---

## Answers

1. The app code, the exact Python packages, the model files (here the two retrieval models), and the command that starts it (plus settings such as the default port and a health check).
2. Docker caches layers. Packages and models change rarely, so putting them first means a code change only rebuilds the last few fast layers.
3. Any two of: `.venv`, `hf_home`, `_runs`, `_outputs`, `lesson_*`, `tests`, `.git`, `__pycache__`, `.env`. Keeping `.env` out matters because it holds secrets, and anyone with the image could read them.
4. By its service name: `LLM_BASE_URL=http://llm:8800/v1`; Compose puts both services on one private network with DNS for service names. Only the API needs to be reachable from outside, so the model server stays private (smaller attack surface).
5. B. Azure AI Foundry became Microsoft Foundry in November 2025, and Vertex AI became Gemini Enterprise Agent Platform in April 2026.
6. The start command uses `--port $PORT` with a default of 8080. We ran the same image locally with `PORT=9090` and production settings and checked `/health`.
7. It stops the app at startup with "LLM_API_KEY is not set for prod: refusing to start". A deploy fails visibly at once (and the platform keeps the old version running), instead of a customer hitting the error later.
8. GitHub mints a short-lived OIDC token that says which repository and branch is running. Google (Workload Identity Federation) checks it and returns short-lived access for a service account, so there is no long-lived key to leak.
9. So production runs exactly the bytes that passed the staging smoke test (a rebuild could pull different packages). The `production` environment has required reviewers.
10. "What time do stores close on Saturday?" got the cached answer to the Sunday question (similarity 0.95). The app's semantic threshold is now 0.97, which had no wrong hits on the 40 requests.
11. The escalation checks only catch refusals and made-up numbers, so most of the small model's wrong answers never escalate (only 3 of 60 did). Improve the signal first, for example with a check measured on the eval set, then re-run the table.
12. C. Raising the threshold hides the problem; it doesn't help anyone.

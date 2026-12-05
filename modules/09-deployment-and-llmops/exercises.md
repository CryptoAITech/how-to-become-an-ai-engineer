# Module 9 exercises

Setup is in `code/README.md`. Reference code for every lesson is in `code/`; everything was run locally for the video except the cloud deploy (`deploy/cloudrun.sh`), the GitHub Actions workflow and `lesson_9_6/vllm_serve.sh`, which were written from the docs and not run. Recorded outputs are in `code/_outputs/`. Latency depends on your machine; the method is what you're practicing.

## 9.1 Docker your AI app
Make the API image smaller: try a multi-stage build, or move the cross-encoder download behind a build argument so a "lite" image skips it. Rebuild and compare `docker images` sizes.
*Done when:* you have two image sizes side by side, the app still answers through `docker compose up`, and you can say what you traded away.

## 9.2 Deploy to one cloud
Pick the cloud your target employers use (job posts tell you). Using its free tier and a budget alert, deploy the API image to its container service (Cloud Run, AWS App Runner or Azure Container Apps), with the model key in its secret manager. Point `LLM_BASE_URL` at a real provider.
*Done when:* you have a public HTTPS URL that answers `/health` and `/ask`, the key is not visible in the service's plain environment variables, and you've set a max-instances limit. Delete the service when you're done if you don't want to keep paying.

## 9.3 CI/CD, secrets and environments
Push the code to your own GitHub repository, set up Workload Identity Federation (or your cloud's OIDC equivalent), create `staging` and `production` environments, and add yourself as a required reviewer on production.
*Done when:* a push to `main` deploys staging automatically, production waits for your approval, and no cloud key is stored in GitHub secrets.

## 9.4 Caching, rate limits, routing
Add 20 lines of your own near-duplicate questions to `lesson_9_4/traffic.txt` (for example, pairs that differ by one word but have different answers) and re-run `cache_demo.py`. Then improve the router's escalation signal and re-run `route_eval.py` and `route_table.py`.
*Done when:* you can name the highest threshold with zero wrong hits on your traffic, and your cascade row beats 41/60, with its cost per 1,000 requests next to it.

## 9.5 Monitoring
Add a `quality` signal: log whether each answer passed the Module 7 code checks, and add an alert rule for it in `monitor.py`. Re-run the load test.
*Done when:* `monitor.py` prints your new line, and you've written down what threshold would page you and why.

## 9.6 Running open models
Install Ollama on your own computer and `ollama pull qwen2.5:1.5b` (or another model your machine can run). Point the app at it with the three settings from the lesson and run `ollama_eval.py` after changing the model name in its `OLLAMA` line.
*Done when:* you have a passed/60 score and p50 latency for your model next to 36/60 for the 0.5B 4-bit model, and a sentence on whether you'd self-host it.

# Module 9 · Deployment, LLMOps and cloud: code

Everything here ran locally on the machine used to record the course (CPU only, no paid API key). The "LLM" is the course's local stand-in server (`local_llm/server.py`, an OpenAI-compatible endpoint running Qwen2.5-0.5B-Instruct, and 1.5B for the routing comparison) or a local Ollama server.

**Not run:** nothing was deployed to a cloud and no cloud account was created. `deploy/cloudrun.sh`, `deploy/CLOUDS.md` and `.github/workflows/deploy.yml` were written from the providers' current docs (checked 2026-12-04/05) and checked with `actionlint`, but never executed against real accounts. `lesson_9_6/vllm_serve.sh` needs an NVIDIA GPU and was not run.

```
pip install -r requirements.txt
export HF_HOME=$PWD/hf_home      # optional: keep the model cache here
cp .env.example .env             # local settings; never commit .env
```

| path | what it shows |
|---|---|
| `app/` | the Module 5/7 Northwind assistant behind FastAPI: `settings.py` (one settings object per environment, refuses to start in staging/prod without a key), `main.py` (`/ask`, `/health`, `/ready`, `/metrics`), `cache.py` (exact + semantic), `ratelimit.py` (token bucket, 429 + Retry-After), `router.py` (small model first, escalate to the large one), `costs.py`, `obs.py` (JSON logs + Prometheus metrics) |
| `Dockerfile`, `.dockerignore`, `compose.yaml` (+ `compose.box.yaml`, see below) | 9.1: the API image (non-root, models baked in, health check, honours `PORT`) and a two-service stack with the local LLM (`local_llm/Dockerfile`) |
| `deploy/` | 9.2: three-cloud overview (`CLOUDS.md`, Amazon Bedrock / Microsoft Foundry / Google's Gemini Enterprise Agent Platform, formerly Vertex AI) and a Google Cloud Run script with Secret Manager (`cloudrun.sh`, **not run**) |
| `.github/workflows/deploy.yml` | 9.3: test → build and push → staging → manual approval → production, keyless auth via Workload Identity Federation (OIDC) (**not run**) |
| `lesson_9_3/` | print the settings each environment would get (the key is never shown) |
| `lesson_9_4/` | cache thresholds on 40 realistic requests (`cache_demo.py`), a rate-limit burst (`burst.py`), small / large / cascade routing on the 60 Module 7 eval cases with cost (`route_eval.py`, `route_table.py`) |
| `lesson_9_5/` | a load test with a simulated model outage (`load_test.py`) and a monitor that reads the JSON logs and checks alert rules (`monitor.py`) |
| `lesson_9_6/` | Ollama `Modelfile` (from a GGUF file), the eval on Ollama (`ollama_eval.py`), and a vLLM serve command (`vllm_serve.sh`, **not run**) |
| `evals/`, `kb/` | copied from Module 7 |

Run order (local LLM servers first: `PORT=8800 python local_llm/server.py` and `PORT=8801 LOCAL_MODEL=Qwen/Qwen2.5-1.5B-Instruct python local_llm/server.py`):

```
python tests/test_module9.py
docker build -t northwind-api . && docker build -t northwind-llm local_llm
docker compose up -d --wait && curl localhost:8080/health && docker compose down
python lesson_9_3/show_settings.py
python lesson_9_4/cache_demo.py
python lesson_9_4/route_eval.py && python lesson_9_4/route_table.py
python lesson_9_5/load_test.py && python lesson_9_5/monitor.py lesson_9_5/requests.log
ollama create qwen2.5-0.5b -f lesson_9_6/Modelfile && python lesson_9_6/ollama_eval.py
python run_demos.py              # re-records every terminal demo shown in the videos
```

Results recorded for the videos are in `_outputs/` (terminal output) and `_runs/` (per-case rows). Latency numbers come from a shared CPU box and will differ on your machine; pass/fail counts are deterministic (temperature 0).

Compose note: the recording machine ran inside a sandbox whose firewall dropped traffic between containers on new Docker networks. The recording therefore ran `COMPOSE_FILE=compose.yaml:compose.box.yaml docker compose up`, which puts both services on Docker's default bridge with a link (said in the video). On a normal machine, plain `docker compose up` works.

Ollama note: `ollama pull` could not reach the model registry from the recording machine, so the model was created from the official Qwen GGUF file on Hugging Face with a Modelfile. On a normal connection `ollama pull qwen2.5:0.5b` does the same in one step.

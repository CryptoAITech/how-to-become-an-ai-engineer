"""Settings come from environment variables: one set per environment (dev, staging, prod), never from code."""
import os
from dataclasses import dataclass, field

@dataclass(frozen=True)
class Settings:
    env: str                                       # dev | staging | prod
    llm_base_url: str                              # any OpenAI-compatible server
    llm_api_key: str = field(repr=False)           # repr=False: the key never shows up in logs or errors
    llm_api: str = "responses"                     # "responses", or "chat" for Ollama and vLLM
    model_small: str = "qwen2.5-0.5b-instruct"
    model_large: str = "qwen2.5-1.5b-instruct"
    large_base_url: str = ""                       # the large model may live on another server
    rate_per_min: int = 30                         # requests per minute per API key
    cache_ttl_s: int = 3600

def load():
    e = os.environ.get
    s = Settings(env=e("APP_ENV", "dev"), llm_base_url=e("LLM_BASE_URL", "http://127.0.0.1:8800/v1"),
                 llm_api_key=e("LLM_API_KEY", "local"), llm_api=e("LLM_API", "responses"),
                 model_small=e("MODEL_SMALL", "qwen2.5-0.5b-instruct"),
                 model_large=e("MODEL_LARGE", "qwen2.5-1.5b-instruct"), large_base_url=e("LARGE_BASE_URL", ""),
                 rate_per_min=int(e("RATE_PER_MIN", "30")), cache_ttl_s=int(e("CACHE_TTL_S", "3600")))
    if s.env not in ("dev", "staging", "prod"):
        raise SystemExit(f"APP_ENV must be dev, staging or prod, not {s.env!r}")
    if s.env != "dev" and s.llm_api_key in ("", "local"):
        raise SystemExit(f"LLM_API_KEY is not set for {s.env}: refusing to start")   # fail fast, not at request 1
    return s

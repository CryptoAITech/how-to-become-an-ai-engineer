"""Settings come from the environment. A missing value stops the app at startup, not on the first request."""
import os
from dataclasses import dataclass

REQUIRED = ["OIDC_ISSUER", "OIDC_AUDIENCE", "DATABASE_URL", "LLM_BASE_URL", "LLM_API_KEY"]

@dataclass(frozen=True)
class Settings:
    issuer: str
    audience: str
    database_url: str
    llm_base_url: str
    llm_api_key: str
    llm_model: str = "gpt-6-luna"
    web_origin: str = "http://localhost:5173"
    jwks_url: str | None = None      # only when the API reaches the provider by another name (containers)

def load(env=os.environ):
    missing = [k for k in REQUIRED if not env.get(k)]
    if missing:
        raise RuntimeError(f"missing settings: {', '.join(missing)}")
    return Settings(env["OIDC_ISSUER"], env["OIDC_AUDIENCE"], env["DATABASE_URL"], env["LLM_BASE_URL"],
                    env["LLM_API_KEY"], env.get("LLM_MODEL", "gpt-6-luna"),
                    env.get("WEB_ORIGIN", "http://localhost:5173"), env.get("OIDC_JWKS_URL"))

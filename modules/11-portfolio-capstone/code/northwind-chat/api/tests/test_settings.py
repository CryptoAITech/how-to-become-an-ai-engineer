import pytest

from app.settings import load


def test_missing_settings_stop_startup():
    with pytest.raises(RuntimeError, match="OIDC_ISSUER"):
        load({"DATABASE_URL": "postgresql://x", "LLM_BASE_URL": "http://x", "LLM_API_KEY": "k",
              "OIDC_AUDIENCE": "northwind-api"})

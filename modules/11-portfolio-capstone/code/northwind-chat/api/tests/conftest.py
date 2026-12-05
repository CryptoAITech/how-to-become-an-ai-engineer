"""Test helpers: our own signing key in place of Keycloak's, a fake search and a fake model.
The usage tests need a real Postgres: set TEST_DATABASE_URL (CI starts one as a service)."""
import os
import time
from types import SimpleNamespace

import jwt
import psycopg
import pytest
from cryptography.hazmat.primitives.asymmetric import rsa
from fastapi.testclient import TestClient

from app.auth import Verifier
from app.main import create_app
from app.settings import Settings

ISS, AUD = "http://issuer.test/realms/northwind", "northwind-api"
KEY = rsa.generate_private_key(public_exponent=65537, key_size=2048)
DSN = os.environ.get("TEST_DATABASE_URL")


def token(sub="user-1", name="ana", aud=AUD, iss=ISS, exp_in=300, key=KEY, alg="RS256"):
    claims = {"sub": sub, "preferred_username": name, "aud": aud, "iss": iss, "exp": int(time.time()) + exp_in}
    return jwt.encode(claims, key, algorithm=alg, headers={"kid": "test"})


class FakeJWKS:                                   # stands in for PyJWKClient: always returns our public key
    def get_signing_key_from_jwt(self, _token):
        return SimpleNamespace(key=KEY.public_key())


class FakeLLM:
    """Mimics the streaming Responses API: a few text deltas, then the usage."""
    def __init__(self, pieces=("Links are valid ", "for 30 minutes."), fail=False):
        self.pieces, self.fail, self.calls = pieces, fail, 0
        self.responses = self

    async def create(self, **kw):
        self.calls += 1
        if self.fail:
            raise RuntimeError("model server down")
        async def events():
            for p in self.pieces:
                yield SimpleNamespace(type="response.output_text.delta", delta=p)
            usage = SimpleNamespace(input_tokens=200, output_tokens=10)
            yield SimpleNamespace(type="response.completed", response=SimpleNamespace(usage=usage))
        return events()


def fake_retrieve(question):
    relevant = "weather" not in question
    return [dict(title="account / Password reset", text="Reset links are valid for 30 minutes.")], relevant


@pytest.fixture
def db():
    if not DSN:
        pytest.skip("set TEST_DATABASE_URL to run tests that need Postgres")
    with psycopg.connect(DSN) as conn:
        conn.execute("DROP TABLE IF EXISTS requests, users, plans")
    return DSN


@pytest.fixture
def make_client(db):
    def make(llm=None):
        s = Settings(ISS, AUD, db, "http://llm.test/v1", "test-key")
        app = create_app(s, verify=Verifier(ISS, AUD, jwks=FakeJWKS()), retrieve=fake_retrieve,
                         llm_client=llm or FakeLLM())
        return TestClient(app)
    return make


def events(resp):
    """Parse an SSE response body into [(event, data)]."""
    out, ev = [], None
    for line in resp.iter_lines():
        if line.startswith("event: "):
            ev = line[7:]
        elif line.startswith("data: "):
            out.append((ev, line[6:]))
    return out

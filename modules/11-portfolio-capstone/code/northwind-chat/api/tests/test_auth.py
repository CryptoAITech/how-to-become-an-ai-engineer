import jwt
from conftest import KEY, token


def get_usage(client, tok):
    return client.get("/me/usage", headers={"Authorization": f"Bearer {tok}"})


def test_no_token_is_401(make_client):
    r = make_client().get("/me/usage")
    assert r.status_code == 401 and r.headers["www-authenticate"] == "Bearer"


def test_valid_token_is_accepted(make_client):
    r = get_usage(make_client(), token())
    assert r.status_code == 200 and r.json()["plan"] == "free"


def test_bad_tokens_are_rejected(make_client):
    c = make_client()
    bad = {
        "expired": token(exp_in=-10),
        "other audience": token(aud="some-other-api"),
        "other issuer": token(iss="http://evil.test/realms/northwind"),
        "alg none": jwt.encode({"sub": "x", "aud": "northwind-api"}, None, algorithm="none"),
        "shared-secret HS256": token(key="a-guessable-secret", alg="HS256"),
    }
    for name, tok in bad.items():
        assert get_usage(c, tok).status_code == 401, name


def test_key_is_ours():                           # sanity: the fixture really signs with RS256
    assert jwt.get_unverified_header(token())["alg"] == "RS256" and KEY.key_size == 2048

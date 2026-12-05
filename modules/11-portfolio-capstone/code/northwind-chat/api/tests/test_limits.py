from concurrent.futures import ThreadPoolExecutor

import psycopg
from conftest import DSN, token

from app import usage
from app.auth import User


def set_plan(name, plan):
    with psycopg.connect(DSN) as conn:
        conn.execute("UPDATE users SET plan = %s WHERE username = %s", (plan, name))


def test_trial_plan_stops_at_three(make_client):
    c, h = make_client(), {"Authorization": f"Bearer {token(sub='u-ben', name='ben')}"}
    c.get("/me/usage", headers=h)                 # first sign-in creates the user on the free plan
    set_plan("ben", "trial")
    codes = [c.post("/chat", json={"question": "reset link?"}, headers=h).status_code for _ in range(4)]
    assert codes == [200, 200, 200, 429]
    r = c.post("/chat", json={"question": "reset link?"}, headers=h)
    assert int(r.headers["retry-after"]) > 0 and "trial" in r.json()["detail"]


def test_parallel_requests_cannot_overshoot(make_client):
    make_client()                                 # creates the schema
    ben = User("u-ben", "ben")
    usage.today(DSN, ben)
    set_plan("ben", "trial")

    def try_once(_):
        try:
            usage.reserve(DSN, ben)
            return "ok"
        except usage.LimitReached:
            return "limit"

    with ThreadPoolExecutor(10) as ex:
        results = list(ex.map(try_once, range(10)))
    assert results.count("ok") == 3               # the row lock makes check-and-claim one step


def test_token_budget_also_counts(make_client):
    make_client()
    ana = User("u-ana", "ana")
    rid, _ = usage.reserve(DSN, ana)
    usage.finish(DSN, rid, "ok", "gpt-6-luna", 15000, 5000, 0.0, 10, 20)   # 20,000 tokens: the free budget
    try:
        usage.reserve(DSN, ana)
        raise AssertionError("should be over the token budget")
    except usage.LimitReached as e:
        assert e.usage.tokens_used == 20000

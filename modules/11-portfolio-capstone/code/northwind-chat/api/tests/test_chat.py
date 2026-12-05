import json

import psycopg
from conftest import DSN, FakeLLM, events, token

H = {"Authorization": f"Bearer {token()}"}


def ask(client, q):
    with client.stream("POST", "/chat", json={"question": q}, headers=H) as r:
        return r.status_code, events(r)


def test_stream_order_and_cost(make_client):
    status, ev = ask(make_client(), "How long is a reset link valid?")
    assert status == 200
    assert [e for e, _ in ev] == ["sources", "token", "token", "done"]
    done = json.loads(ev[-1][1])
    assert done["tokens_in"] == 200 and done["tokens_out"] == 10
    assert done["cost_usd"] == (200 * 0.10 + 10 * 0.50) / 1e6          # gpt-6-luna list price


def test_refusal_skips_the_model_and_costs_nothing(make_client):
    llm = FakeLLM()
    status, ev = ask(make_client(llm), "What's the weather on Mars?")
    assert llm.calls == 0 and ev[0] == ("sources", "[]")
    assert json.loads(ev[-1][1])["cost_usd"] == 0


def test_model_failure_is_an_error_event_and_logged(make_client):
    status, ev = ask(make_client(FakeLLM(fail=True)), "How long is a reset link valid?")
    assert ev[-1][0] == "error" and "model server down" not in ev[-1][1]   # no internals leak to the user
    with psycopg.connect(DSN) as conn:
        assert conn.execute("SELECT status FROM requests").fetchall() == [("error",)]


def test_question_is_validated(make_client):
    r = make_client().post("/chat", json={"question": ""}, headers=H)
    assert r.status_code == 422

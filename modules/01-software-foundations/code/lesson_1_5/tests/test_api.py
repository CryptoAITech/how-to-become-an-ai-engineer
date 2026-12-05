from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json() == {"status": "ok"}


def test_create_and_read_note():
    r = client.post("/notes", json={"text": "ship small APIs"})
    assert r.status_code == 201
    note = r.json()
    assert note["words"] == 3
    assert client.get(f"/notes/{note['id']}").json()["text"] == "ship small APIs"


def test_empty_note_is_rejected():
    assert client.post("/notes", json={"text": ""}).status_code == 422

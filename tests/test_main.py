from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_healthz():
    assert client.get("/healthz").json()["status"] == "ok"


def test_version_shape():
    body = client.get("/version").json()
    assert set(body) == {"version", "sha"}


def test_get_existing_quote():
    assert client.get("/quotes/1").status_code == 200


# def test_missing_quote_is_404():
#     assert client.get("/quotes/9999").status_code == 404


# def test_create_quote():
#     r = client.post("/quotes", json={"text": "Ship small."})
#     assert r.status_code == 201
#     assert r.json()["id"] > 0
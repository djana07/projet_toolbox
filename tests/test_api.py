import pytest
from fastapi.testclient import TestClient
from app_api.main import app

client = TestClient(app)

def test_post_get():
    r = client.post("/data", json={"name": "test", "value": 42})
    assert r.status_code == 200
    data = client.get("/data").json()
    assert any(d["name"] == "test" for d in data)
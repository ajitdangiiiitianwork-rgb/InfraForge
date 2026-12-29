from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_health_ok():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "ok", "redis": "connected"}


def test_index_increments_visit_count():
    first = client.get("/")
    second = client.get("/")

    assert first.status_code == 200
    assert second.status_code == 200
    assert first.json()["service"] == "InfraForge API"
    assert second.json()["total_hits"] == first.json()["total_hits"] + 1
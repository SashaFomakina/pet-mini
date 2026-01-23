from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_vuln_demo_echo() -> None:
    response = client.get("/vuln-demo", params={"name": "alice"})
    assert response.status_code == 200
    assert response.json() == {"hello": "alice"}


def test_root_message() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "message" in response.json()

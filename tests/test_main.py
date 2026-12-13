from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_read_root_defaults(monkeypatch) -> None:
    """Verify root endpoint returns expected metadata with default env vars."""
    monkeypatch.delenv("APP_VERSION", raising=False)
    monkeypatch.delenv("COMMIT_SHA", raising=False)

    response = client.get("/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["app"] == "k8s-ci-demo-app"
    assert payload["version"] == "dev"
    assert payload["commit_sha"] == "local"
    assert payload["status"] == "ok"
    assert isinstance(payload["hostname"], str) and len(payload["hostname"]) > 0


def test_read_root_custom_env(monkeypatch) -> None:
    """Verify root endpoint reflects APP_VERSION and COMMIT_SHA env vars."""
    monkeypatch.setenv("APP_VERSION", "1.2.3")
    monkeypatch.setenv("COMMIT_SHA", "abc1234")

    response = client.get("/")

    assert response.status_code == 200
    payload = response.json()
    assert payload["version"] == "1.2.3"
    assert payload["commit_sha"] == "abc1234"


def test_healthz() -> None:
    """Verify healthz endpoint returns 200 healthy."""
    response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

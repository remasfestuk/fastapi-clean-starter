from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app, raise_server_exceptions=False)


def test_health_endpoint_returns_ok() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_global_exception_handler_hides_internal_details() -> None:
    app.add_api_route("/_test_boom", lambda: 1 / 0)

    response = client.get("/_test_boom")

    assert response.status_code == 500
    assert response.json() == {"detail": "Internal server error"}
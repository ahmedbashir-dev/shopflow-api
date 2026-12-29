from fastapi import status
from fastapi.testclient import TestClient


def test_liveness_returns_200(client: TestClient) -> None:
    response = client.get("/health/live")

    assert response.status_code == status.HTTP_200_OK


def test_liveness_returns_expected_body(client: TestClient) -> None:
    response = client.get("/health/live")

    assert response.json() == {"status": "ok"}


def test_liveness_returns_json_content_type(client: TestClient) -> None:
    response = client.get("/health/live")

    assert response.headers.get("content-type") == "application/json"


def test_liveness_rejects_post_method(client: TestClient) -> None:
    response = client.post("/health/live")

    assert response.status_code == status.HTTP_405_METHOD_NOT_ALLOWED


def test_unknown_health_endpoint_returns_404(client: TestClient) -> None:
    response = client.get("/health/unknown")

    assert response.status_code == status.HTTP_404_NOT_FOUND

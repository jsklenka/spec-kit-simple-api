"""Contract tests for /health endpoint."""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_health_returns_200():
    """Test that /health returns 200 status code."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_correct_status():
    """Test that /health returns the expected status."""
    response = client.get("/health")
    data = response.json()
    assert data == {"status": "ok"}


def test_health_returns_json():
    """Test that /health returns JSON content type."""
    response = client.get("/health")
    assert response.headers["content-type"] == "application/json"


def test_health_404_for_nonexistent_route():
    """Test that non-existent routes return 404 with structured error."""
    response = client.get("/healthz")
    assert response.status_code == 404
    data = response.json()
    assert "code" in data
    assert "message" in data
    assert data["code"] == "not_found"


def test_health_405_for_wrong_method():
    """Test that wrong HTTP method returns 405 with structured error."""
    response = client.post("/health")
    assert response.status_code == 405
    data = response.json()
    assert "code" in data
    assert "message" in data
    assert data["code"] == "method_not_allowed"

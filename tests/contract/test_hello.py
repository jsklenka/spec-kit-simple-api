"""Contract tests for /hello endpoint."""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_hello_returns_200():
    """Test that /hello returns 200 status code."""
    response = client.get("/hello")
    assert response.status_code == 200


def test_hello_returns_correct_message():
    """Test that /hello returns the expected message."""
    response = client.get("/hello")
    data = response.json()
    assert data == {"message": "Hello, world!"}


def test_hello_returns_json():
    """Test that /hello returns JSON content type."""
    response = client.get("/hello")
    assert response.headers["content-type"] == "application/json"


def test_hello_404_for_nonexistent_route():
    """Test that non-existent routes return 404 with structured error."""
    response = client.get("/nonexistent")
    assert response.status_code == 404
    data = response.json()
    assert "code" in data
    assert "message" in data
    assert data["code"] == "not_found"


def test_hello_405_for_wrong_method():
    """Test that wrong HTTP method returns 405 with structured error."""
    response = client.post("/hello")
    assert response.status_code == 405
    data = response.json()
    assert "code" in data
    assert "message" in data
    assert data["code"] == "method_not_allowed"

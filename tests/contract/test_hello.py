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


def test_hello_with_name():
    """Test that /hello?name=X returns personalized greeting."""
    response = client.get("/hello?name=Alice")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Hello, Alice!"}


def test_hello_backward_compatibility():
    """Test that /hello without parameters still returns default greeting."""
    response = client.get("/hello")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Hello, world!"}


def test_hello_empty_name():
    """Test that /hello?name= (empty string) returns default greeting."""
    response = client.get("/hello?name=")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Hello, world!"}


def test_hello_whitespace_trimming():
    """Test that /hello?name= with whitespace trims correctly."""
    response = client.get("/hello?name=%20Bob%20")
    assert response.status_code == 200
    data = response.json()
    assert data == {"message": "Hello, Bob!"}


def test_hello_name_too_long():
    """Test that /hello?name= with >100 chars returns 422 validation error."""
    long_name = "A" * 101
    response = client.get(f"/hello?name={long_name}")
    assert response.status_code == 422
    data = response.json()
    # FastAPI validation error - could be in 'detail' or custom error format
    assert "code" in data or "detail" in data


"""Integration tests for API documentation."""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


def test_docs_accessible():
    """Test that /docs route is accessible."""
    response = client.get("/docs")
    assert response.status_code == 200


def test_openapi_json_accessible():
    """Test that /openapi.json is accessible."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/json"


def test_hello_endpoint_in_openapi():
    """Test that /hello endpoint appears in OpenAPI spec."""
    response = client.get("/openapi.json")
    data = response.json()
    assert "/hello" in data["paths"]
    assert "get" in data["paths"]["/hello"]


def test_hello_has_description_in_docs():
    """Test that /hello has summary and description in OpenAPI."""
    response = client.get("/openapi.json")
    data = response.json()
    hello_get = data["paths"]["/hello"]["get"]
    assert "summary" in hello_get
    assert "description" in hello_get
    assert hello_get["summary"] == "Return Hello World or Personalized Greeting"


def test_health_endpoint_in_openapi():
    """Test that /health endpoint appears in OpenAPI spec."""
    response = client.get("/openapi.json")
    data = response.json()
    assert "/health" in data["paths"]
    assert "get" in data["paths"]["/health"]


def test_health_has_description_in_docs():
    """Test that /health has summary and description in OpenAPI."""
    response = client.get("/openapi.json")
    data = response.json()
    health_get = data["paths"]["/health"]["get"]
    assert "summary" in health_get
    assert "description" in health_get
    assert health_get["summary"] == "Health Check"


def test_docs_loads_and_shows_both_endpoints():
    """Test that /docs loads and includes both hello and health endpoints."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    data = response.json()
    
    # Verify both endpoints are present
    assert "/hello" in data["paths"]
    assert "/health" in data["paths"]
    
    # Verify app metadata
    assert data["info"]["title"] == "Hello + Health API"
    assert data["info"]["version"] == "1.0.0"


def test_docs_shows_name_parameter():
    """Test that /hello endpoint shows the optional name query parameter in OpenAPI."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    data = response.json()
    
    hello_get = data["paths"]["/hello"]["get"]
    assert "parameters" in hello_get
    
    # Find the name parameter
    name_param = None
    for param in hello_get["parameters"]:
        if param["name"] == "name":
            name_param = param
            break
    
    assert name_param is not None, "name parameter not found in OpenAPI spec"
    assert name_param["in"] == "query"
    assert name_param["required"] is False
    # Schema might be nested or use anyOf for optional types
    schema = name_param.get("schema", {})
    # Check maxLength is present (key validation constraint)
    assert "maxLength" in schema or ("anyOf" in schema and any("maxLength" in s for s in schema["anyOf"]))


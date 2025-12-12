# Hello + Health API

A minimal FastAPI-based HTTP JSON service with hello and health endpoints.

## Features

- `GET /hello` - Returns a greeting message
- `GET /health` - Returns API health status
- `GET /docs` - Interactive API documentation (Swagger UI)
- `GET /openapi.json` - OpenAPI specification

## Requirements

- Python 3.11+

## Installation

```bash
pip install -r requirements.txt
```

## Running the API

```bash
uvicorn src.main:app --reload --port 8000
```

The API will be available at `http://localhost:8000`

## Endpoints

### GET /hello

Returns a greeting message.

**Response:**
```json
{
  "message": "Hello, world!"
}
```

### GET /health

Returns the health status of the API.

**Response:**
```json
{
  "status": "ok"
}
```

### GET /docs

Interactive API documentation (Swagger UI).

## Running Tests

```bash
pytest -v
```

Run with coverage:
```bash
pytest --cov=src --cov-report=term-missing
```

## Configuration

Configuration is managed via environment variables:

- `APP_NAME` - Application name (default: "Hello + Health API")
- `APP_VERSION` - Application version (default: "1.0.0")
- `LOG_LEVEL` - Logging level (default: "INFO")
- `PORT` - Server port (default: "8000")

## Architecture

- **src/main.py** - FastAPI application entrypoint with middleware and error handlers
- **src/api/routes.py** - API route definitions
- **src/api/models.py** - Pydantic response models
- **src/config/settings.py** - Configuration management
- **tests/** - Contract and integration tests

## Error Handling

All errors return structured JSON responses:

```json
{
  "code": "error_code",
  "message": "Human readable message",
  "details": {}
}
```

## Observability

Each request is logged with:
- HTTP method
- Path
- Status code
- Duration (ms)
- Trace ID

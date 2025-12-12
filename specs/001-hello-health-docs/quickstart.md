# Quickstart: Hello + Health API (FastAPI)

## Prerequisites

- Python 3.11
- `pip install fastapi uvicorn pytest httpx`

## Run the API

```bash
uvicorn src.main:app --reload --port 8000
```

## Endpoints

- `GET http://localhost:8000/hello` → `{ "message": "Hello, world!" }`
- `GET http://localhost:8000/health` → `{ "status": "ok" }`
- Docs: `http://localhost:8000/docs`

## Tests

```bash
pytest -q
```

## Export OpenAPI

FastAPI serves OpenAPI at `http://localhost:8000/openapi.json`.
To store contract under specs:

```bash
curl -s http://localhost:8000/openapi.json > specs/001-hello-health-docs/contracts/openapi.json
```

# Quickstart: Hello Custom Message (Feature 002)

## Prerequisites

- Python 3.12.11 (existing virtual environment)
- Dependencies already installed: FastAPI 0.104.1, Uvicorn 0.24.0, pytest 7.4.3, httpx 0.25.2

## Run the API

```bash
# Activate virtual environment
source .venv/bin/activate

# Run server
uvicorn src.main:app --reload --port 8000
```

## Endpoints

### Hello with Optional Name Parameter

**Default (unchanged)**:
```bash
curl http://localhost:8000/hello
# Response: { "message": "Hello, world!" }
```

**Personalized greeting (new)**:
```bash
curl "http://localhost:8000/hello?name=Alice"
# Response: { "message": "Hello, Alice!" }
```

**Edge cases**:
```bash
# Empty name → default response
curl "http://localhost:8000/hello?name="
# Response: { "message": "Hello, world!" }

# Whitespace trimming
curl "http://localhost:8000/hello?name=%20Bob%20"
# Response: { "message": "Hello, Bob!" }

# Name too long (>100 chars) → validation error
curl "http://localhost:8000/hello?name=$(printf 'A%.0s' {1..101})"
# Response: HTTP 422 with validation error details
```

### Other Endpoints (unchanged)

- `GET http://localhost:8000/health` → `{ "status": "ok" }`
- Docs: `http://localhost:8000/docs` (now shows `name` parameter)

## Tests

```bash
# Run all tests
pytest

# Run only hello endpoint tests
pytest tests/contract/test_hello.py -v

# Run with coverage
pytest --cov=src --cov-report=term-missing
```

## Verify Contract Update

View updated OpenAPI spec in browser:
```
http://localhost:8000/docs
```

Or export to file:
```bash
curl -s http://localhost:8000/openapi.json > specs/002-hello-custom-message/contracts/openapi.json
```

## Version Info

- **API Version**: 1.1.0 (MINOR bump from 1.0.0)
- **Change Type**: Additive (backward compatible)
- **Contract**: `specs/002-hello-custom-message/contracts/openapi.yaml`
- **Changelog**: `specs/002-hello-custom-message/contracts/CHANGELOG.md`

## Implementation Notes

- Route modified: `src/api/routes.py` (added `name` query parameter)
- Tests updated: `tests/contract/test_hello.py` (added parameter tests)
- No changes to: `src/api/models.py`, `src/config/settings.py`, `src/main.py`

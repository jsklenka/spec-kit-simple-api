# Research: Hello + Health API (FastAPI)

**Date**: 2025-12-12
**Scope**: Minimal API with `/hello`, `/health`, and `/docs` using FastAPI. Configuration separated from code.

## Decisions

- **Framework**: FastAPI
  - Rationale: Built-in OpenAPI generation, automatic `/docs` (Swagger UI), async support, type hints via Pydantic.
  - Alternatives: Flask + apispec (more boilerplate), Starlette (lower-level), Django REST Framework (heavier).

- **Docs Route**: `/docs`
  - Rationale: FastAPI provides Swagger UI at `/docs` by default; meets spec requirement immediately.
  - Alternatives: Redoc at `/redoc` (also available), static `/openapi.json` for contract export.

- **Testing**: pytest + httpx TestClient
  - Rationale: Standard testing stack for FastAPI; easy request assertions.
  - Alternatives: unittest, requests (not ideal for ASGI TestClient).

- **Configuration**: `src/config/settings.py` using environment variables
  - Rationale: Separation of configuration from code; supports different environments.
  - Alternatives: pydantic-settings, dynaconf (overkill for minimal API).

## Best Practices

- Contract-first alignment: Define response models (`HelloResponse`, `HealthResponse`) and rely on FastAPI to generate OpenAPI.
- Error handling: Use HTTPException and custom handlers to return consistent JSON errors (`code`, `message`, `details`).
- Observability: Log per-request basics (method, path, status, latency). Use middleware for timing.
- Versioning: Tag API as v1 in the title; maintain `contracts/CHANGELOG.md` when changing endpoints.

## Consolidated Summary

Decision: FastAPI, default `/docs`, pytest + httpx, env-based settings file.
Rationale: Minimal implementation with built-in docs and OpenAPI, aligned with constitution.
Alternatives considered: Flask/Starlette/DRF for framework; Redoc or only `/openapi.json` for docs; different config libraries.

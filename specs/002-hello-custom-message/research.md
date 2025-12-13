# Research: Hello Custom Message

**Feature**: 002-hello-custom-message  
**Date**: 2025-12-12  
**Status**: Complete

## Overview

This document consolidates research findings for adding an optional `name` query parameter to the existing `GET /hello` endpoint. All technical unknowns from the plan have been resolved using existing implementation patterns.

## Decisions & Rationale

### Decision 1: Query Parameter Implementation Pattern

**Decision**: Use FastAPI's `Query()` with `Optional[str] = None` type hint.

**Rationale**: 
- FastAPI automatically handles query parameter validation and OpenAPI schema generation
- `Optional[str] = None` provides backward compatibility (parameter is optional)
- Existing FastAPI 0.104.1 infrastructure already supports this pattern
- No additional dependencies required

**Alternatives Considered**:
- Path parameter (`/hello/{name}`): Rejected because it breaks backward compatibility with existing `/hello` calls
- Request body: Rejected because GET requests should use query parameters per REST conventions
- Custom middleware: Rejected because FastAPI's built-in query parameter handling is sufficient

**Implementation Pattern**:
```python
from typing import Optional
from fastapi import Query

async def hello(name: Optional[str] = Query(None, max_length=100)):
    if name and name.strip():
        return HelloResponse(message=f"Hello, {name.strip()}!")
    return HelloResponse(message="Hello, world!")
```

### Decision 2: Input Sanitization Strategy

**Decision**: Use FastAPI's `Query()` parameter validation with `max_length=100` and Python's `str.strip()` for whitespace.

**Rationale**:
- FastAPI enforces `max_length` at the framework level before reaching handler code
- Returns HTTP 422 with structured error for invalid input (meets constitution's error handling requirement)
- `str.strip()` removes leading/trailing whitespace safely
- Pydantic's response model ensures output is always valid JSON string

**Alternatives Considered**:
- Regex validation: Rejected because spec doesn't restrict character sets beyond length
- HTML escaping: Not needed because JSON serialization automatically escapes special characters
- Custom validator: Rejected because built-in `max_length` is sufficient for the 100-char requirement

**Security Considerations**:
- JSON response serialization prevents injection attacks
- No SQL/command execution context (stateless endpoint)
- FastAPI's automatic validation prevents oversized inputs

### Decision 3: Backward Compatibility Approach

**Decision**: Make `name` parameter optional with explicit `None` default; preserve existing response for missing/empty values.

**Rationale**:
- Existing clients calling `GET /hello` receive unchanged `{"message":"Hello, world!"}` response
- No API version bump required (additive change is MINOR per semantic versioning)
- OpenAPI spec change is additive (new optional parameter)

**Test Strategy**:
- Contract tests verify both `GET /hello` (no param) and `GET /hello?name=X` scenarios
- Performance tests validate p95 latency remains < 500ms
- Existing integration tests ensure `/docs` reflects new parameter

### Decision 4: OpenAPI Documentation

**Decision**: FastAPI auto-generates OpenAPI schema from `Query()` parameter definition; update `contracts/openapi.yaml` export post-implementation.

**Rationale**:
- FastAPI's automatic OpenAPI generation ensures `/docs` stays in sync with code
- `Query()` parameter includes description, type, max_length constraints
- Export updated schema to `contracts/openapi.yaml` for version control

**Pattern**:
```python
name: Optional[str] = Query(
    None, 
    max_length=100,
    description="Optional name for personalized greeting",
    example="Alice"
)
```

## Technology Best Practices

### FastAPI Query Parameters

**Best Practices Applied**:
1. Use `Query()` for explicit parameter configuration (vs. implicit defaults)
2. Include `max_length` for input validation
3. Add `description` and `example` for OpenAPI docs
4. Use `Optional[str]` type hint for optional parameters
5. Handle `None` and empty string cases explicitly

**Reference**: FastAPI documentation on [Query Parameters](https://fastapi.tiangolo.com/tutorial/query-params/)

### Testing Strategy

**Contract Tests** (test-first approach):
1. `test_hello_default()` - Verify backward compatibility
2. `test_hello_with_name()` - Verify personalized response
3. `test_hello_empty_name()` - Verify empty string handling
4. `test_hello_long_name()` - Verify 422 error for >100 chars
5. `test_hello_whitespace_name()` - Verify trimming behavior

**Integration Tests**:
1. Update `test_docs.py` to verify `name` parameter appears in OpenAPI schema
2. Verify parameter constraints (optional, max_length) in docs

## Open Questions

None - all technical context resolved from existing implementation patterns.

## References

- Existing implementation: `src/api/routes.py`
- FastAPI Query parameter docs: https://fastapi.tiangolo.com/tutorial/query-params/
- Feature 001 patterns: `specs/001-hello-health-docs/plan.md`

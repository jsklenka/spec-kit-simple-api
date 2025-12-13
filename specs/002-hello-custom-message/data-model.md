# Data Model: Hello Custom Message

**Feature**: 002-hello-custom-message  
**Date**: 2025-12-12  
**Status**: Complete

## Overview

This feature extends the existing `/hello` endpoint with minimal data model changes. The response structure remains unchanged; only the input parameters and message generation logic are modified.

## Entities

### HelloResponse (Existing - No Changes)

**Purpose**: Represents the greeting response from the `/hello` endpoint.

**Attributes**:
- `message` (string, required): The greeting message text

**Validation Rules**:
- `message` must be a non-empty string
- Format: "Hello, {name}!" or "Hello, world!"

**State Transitions**: N/A (stateless response model)

**Example**:
```json
{
  "message": "Hello, Alice!"
}
```

**Implementation**: Already defined in `src/api/models.py` as Pydantic model:
```python
class HelloResponse(BaseModel):
    message: str
    
    model_config = ConfigDict(
        json_schema_extra={
            "example": {"message": "Hello, world!"}
        }
    )
```

## Input Parameters

### name (New Query Parameter)

**Purpose**: Optional user-provided name for personalized greeting.

**Type**: `Optional[str]`

**Validation Rules**:
- Optional (default: `None`)
- Maximum length: 100 characters
- Leading/trailing whitespace: stripped before use
- Empty string treated as missing parameter

**Constraints**:
- If `name` is `None` or empty after stripping → use default "world"
- If `name` exceeds 100 characters → return HTTP 422 Validation Error
- If `name` is provided and valid → use in response message

**Error Handling**:
- Input too long: FastAPI returns `{"detail": [{"type": "string_too_long", "loc": ["query", "name"], "msg": "String should have at most 100 characters"}]}`
- Follows existing error response pattern from constitution

## Relationships

```
Request Query Parameter (name)
    ↓
[Input Validation]
    ↓
[Message Generation Logic]
    ↓
HelloResponse (message)
```

**Flow**:
1. Client sends `GET /hello?name=Alice`
2. FastAPI validates `name` parameter (max_length check)
3. Route handler strips whitespace from `name`
4. If `name` is non-empty → `message = f"Hello, {name}!"`
5. Else → `message = "Hello, world!"`
6. Return `HelloResponse(message=message)`

## Data Integrity

**Backward Compatibility**:
- Existing `HelloResponse` schema unchanged
- Existing clients calling `GET /hello` receive identical response
- OpenAPI schema extended with optional parameter (additive change)

**Sanitization**:
- FastAPI enforces `max_length=100` at framework level
- Python `str.strip()` removes whitespace
- JSON serialization escapes special characters automatically

## Changes Summary

| Entity/Parameter | Change Type | Details |
|-----------------|-------------|---------|
| `HelloResponse` | No change | Existing model reused |
| `name` query parameter | New | Optional string, max 100 chars |
| Message generation logic | Modified | Conditional formatting based on parameter presence |

## OpenAPI Schema Impact

**Before** (v1.0.0):
```yaml
/hello:
  get:
    responses:
      '200':
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/HelloResponse'
```

**After** (v1.1.0):
```yaml
/hello:
  get:
    parameters:
      - name: name
        in: query
        required: false
        schema:
          type: string
          maxLength: 100
        description: Optional name for personalized greeting
        example: Alice
    responses:
      '200':
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/HelloResponse'
      '422':
        description: Validation Error
        content:
          application/json:
            schema:
              $ref: '#/components/schemas/HTTPValidationError'
```

## References

- Existing model: `src/api/models.py` (HelloResponse)
- Feature spec: `specs/002-hello-custom-message/spec.md`
- Research decisions: `specs/002-hello-custom-message/research.md`

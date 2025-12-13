# Contracts Changelog: Hello + Health API

## v1.1.0 (2025-12-12) - Feature 002

**Type**: MINOR (additive change, backward compatible)

**Changes**:
- Added optional `name` query parameter to `GET /hello`
  - Type: `string`
  - Max length: 100 characters
  - Description: "Optional name for personalized greeting"
  - Example: "Alice"
- Response format unchanged: `HelloResponse { message: string }`
- New response examples:
  - Default: `{"message": "Hello, world!"}`
  - Personalized: `{"message": "Hello, Alice!"}`
- Added HTTP 422 response for validation errors (parameter exceeds max length)

**Backward Compatibility**: ✅ FULL
- Existing clients calling `GET /hello` receive unchanged response
- Parameter is optional with safe default behavior
- No breaking changes to response schema

**Migration Guide**: None required (additive change)

---

## v1.0.0 (2025-12-12) - Feature 001

**Type**: MAJOR (initial release)

**Changes**:
- Initial contract with endpoints:
  - `GET /hello` → `HelloResponse { message: string }`
  - `GET /health` → `HealthResponse { status: "ok" }`
- Documentation route: `/docs`
- OpenAPI source: `contracts/openapi.yaml`; runtime export planned to `contracts/openapi.json`

**Backward Compatibility**: N/A (initial release)

# Contracts Changelog: Hello + Health API

## v1.0.0 (2025-12-12)
- Initial contract with endpoints:
  - `GET /hello` → `HelloResponse { message: string }`
  - `GET /health` → `HealthResponse { status: "ok" }`
- Documentation route: `/docs`
- OpenAPI source: `contracts/openapi.yaml`; runtime export planned to `contracts/openapi.json`

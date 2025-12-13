# Implementation Plan: Hello Custom Message

**Branch**: `002-hello-custom-message` | **Date**: 2025-12-12 | **Spec**: `specs/002-hello-custom-message/spec.md`
**Input**: Feature specification from `/specs/002-hello-custom-message/spec.md`

**Note**: This template is filled in by the `/speckit.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Extend the existing `GET /hello` endpoint to accept an optional `name` query parameter, returning a personalized greeting (`"Hello, {name}!"`) when provided, while maintaining backward compatibility with the default response (`"Hello, world!"`). Implementation leverages the existing FastAPI infrastructure with minimal changes to routes and response models, validated through contract tests before implementation.

## Technical Context

<!--
  ACTION REQUIRED: Replace the content in this section with the technical details
  for the project. The structure here is presented in advisory capacity to guide
  the iteration process.
-->

**Language/Version**: Python 3.12.11 (existing)  
**Primary Dependencies**: FastAPI 0.104.1, Uvicorn 0.24.0, Pydantic 2.5.0 (existing)  
**Storage**: N/A  
**Testing**: pytest 7.4.3, httpx 0.25.2 (existing TestClient infrastructure)  
**Target Platform**: Linux/macOS server (existing)  
**Project Type**: single (backend API extension)  
**Performance Goals**: `/hello` p95 < 500ms with name parameter (spec SC-001)  
**Constraints**: 100% backward compatibility (spec SC-002); input sanitization (100 char limit, spec SC-004); OpenAPI docs update (spec SC-003)  
**Scale/Scope**: Single endpoint modification; minimal surface area change

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- **Contract-First API**: Update `specs/001-hello-health-docs/contracts/openapi.yaml` to include `name` query parameter; version bump to v1.1.0 (MINOR - additive change per constitution V).
- **Simple HTTP + JSON**: Maintain existing JSON response structure; sanitize `name` input to prevent injection.
- **Test-First (Non-Negotiable)**: Write contract tests for `GET /hello?name=X` before modifying `src/api/routes.py`; ensure backward compatibility tests.
- **Observability & Error Handling**: No new logging requirements; existing middleware captures request/response.
- **Versioning & Compatibility**: MINOR version bump (v1.0.0 → v1.1.0); additive change, no breaking changes; document in `contracts/CHANGELOG.md`.

Status: **PASS** (additive feature; no constitution violations; backward compatible per spec SC-002).

## Project Structure

### Documentation (this feature)

```text
specs/[###-feature]/
├── plan.md              # This file (/speckit.plan command output)
├── research.md          # Phase 0 output (/speckit.plan command)
├── data-model.md        # Phase 1 output (/speckit.plan command)
├── quickstart.md        # Phase 1 output (/speckit.plan command)
├── contracts/           # Phase 1 output (/speckit.plan command)
└── tasks.md             # Phase 2 output (/speckit.tasks command - NOT created by /speckit.plan)
```

### Source Code (repository root)
<!--
  ACTION REQUIRED: Replace the placeholder tree below with the concrete layout
  for this feature. Delete unused options and expand the chosen structure with
  real paths (e.g., apps/admin, packages/something). The delivered plan must
  not include Option labels.
-->

```text
src/
├── api/
│   ├── __init__.py
│   ├── routes.py          # MODIFY: Add name parameter to hello()
│   └── models.py          # NO CHANGE: HelloResponse already defined
├── config/
│   ├── __init__.py
│   └── settings.py        # NO CHANGE
└── main.py                # NO CHANGE

tests/
├── contract/
│   ├── test_hello.py      # MODIFY: Add tests for name parameter
│   └── test_health.py     # NO CHANGE
├── integration/
│   ├── test_docs.py       # MODIFY: Verify name parameter in OpenAPI
│   └── test_perf.py       # NO CHANGE (existing tests cover baseline)
└── conftest.py            # NO CHANGE

specs/001-hello-health-docs/
└── contracts/
    ├── openapi.yaml       # MODIFY: Add name parameter definition
    └── CHANGELOG.md       # MODIFY: Add v1.1.0 entry
```

**Structure Decision**: Reuse existing single backend project structure. Changes isolated to `src/api/routes.py` (add query parameter), `tests/contract/test_hello.py` (new test cases), and contract artifacts (OpenAPI spec + CHANGELOG). No new files required.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| N/A | N/A | N/A |

---

description: "Implementation tasks for Hello + Health API"
---

# Tasks: Hello + Health API

**Input**: Design documents from `/specs/001-hello-health-docs/`
**Prerequisites**: plan.md (required), spec.md (required), research.md, data-model.md, contracts/

**Tests**: Tests included for each user story (contract/integration) per constitution Test-First principle.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [ ] T001 Create source structure per plan in `src/` and `tests/`
- [ ] T002 Initialize Python project dependencies in `requirements.txt` (fastapi, uvicorn, pydantic, pytest, httpx)
- [ ] T003 [P] Configure linting/formatting in `.editorconfig` and `pyproject.toml` (if used)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story

- [ ] T004 [P] Create config module `src/config/settings.py` with env-based settings
- [ ] T005 [P] Create app entrypoint `src/main.py` initializing FastAPI app and wiring routes
- [ ] T006 [P] Create routes module `src/api/routes.py` with router scaffold
- [ ] T007 Implement error handling: structured JSON errors in `src/main.py` (HTTPException handler)
- [ ] T008 Add basic request logging middleware in `src/main.py`

**Checkpoint**: Foundation ready — user stories can begin

---

## Phase 3: User Story 1 - Return Hello World (Priority: P1) 🎯 MVP

**Goal**: `GET /hello` returns `{ "message": "Hello, world!" }` and appears in docs

**Independent Test**: Call `/hello`, expect 200 with body; verify docs list endpoint

### Tests for User Story 1

- [ ] T009 [P] [US1] Contract test for `GET /hello` in `tests/contract/test_hello.py`
- [ ] T010 [P] [US1] Integration test verifying `/hello` listed in docs in `tests/integration/test_docs.py`
- [ ] T010a [P] [US1] Negative tests: 404 not found and 405 method not allowed return structured errors in `tests/contract/test_hello.py`

### Implementation for User Story 1

- [ ] T011 [P] [US1] Define `HelloResponse` model in `src/api/models.py` (or inline schema)
- [ ] T012 [US1] Implement `/hello` route in `src/api/routes.py`
- [ ] T013 [US1] Ensure example and description in FastAPI docs for `/hello`
- [ ] T013a [US1] Ensure error handler returns schema `{ code, message, details? }` for non-2xx

**Checkpoint**: User Story 1 independently functional and testable

---

## Phase 4: User Story 2 - Health Check (Priority: P2)

**Goal**: `GET /health` returns `{ "status": "ok" }` and appears in docs

**Independent Test**: Call `/health`, expect 200 with body; verify docs list endpoint

### Tests for User Story 2

- [ ] T014 [P] [US2] Contract test for `GET /health` in `tests/contract/test_health.py`
- [ ] T014a [P] [US2] Negative tests: 404/405 structured errors in `tests/contract/test_health.py`

### Implementation for User Story 2

- [ ] T015 [P] [US2] Define `HealthResponse` model in `src/api/models.py`
- [ ] T016 [US2] Implement `/health` route in `src/api/routes.py`
- [ ] T017 [US2] Ensure description in FastAPI docs for `/health`

**Checkpoint**: User Story 2 independently functional and testable

---

## Phase 5: User Story 3 - View API Documentation (Priority: P3)

**Goal**: `/docs` is accessible and lists `/hello` and `/health`

**Independent Test**: Navigate to `/docs` and confirm endpoints documented

### Tests for User Story 3

- [ ] T018 [P] [US3] Integration test validates `/docs` loads and shows endpoints in `tests/integration/test_docs.py`

### Implementation for User Story 3

- [ ] T019 [US3] Configure FastAPI application metadata in `src/main.py` (title, version)
- [ ] T020 [US3] Verify OpenAPI availability at `/openapi.json` and export to `specs/001-hello-health-docs/contracts/openapi.json`

**Checkpoint**: Documentation accessible and complete

---

## Phase N: Polish & Cross-Cutting Concerns

- [ ] T021 [P] Add `README.md` with run & test instructions at repository root
- [ ] T022 Improve error payload consistency and examples across endpoints
- [ ] T023 [P] Add simple health metrics logging (counts, latency) in middleware
- [ ] T024 Validate quickstart steps in `specs/001-hello-health-docs/quickstart.md`
- [ ] T025 [P] Performance smoke test: validate `/hello` p95 < 500ms, `/health` p95 < 200ms using simple timing harness in `tests/integration/test_perf.py`

---

## Dependencies & Execution Order

- Setup → Foundational → US1 (MVP) → US2 → US3 → Polish
- User stories are independently testable; each has its own tests and implementation tasks

### User Story Order (Dependency Graph)

- US1 (P1) → US2 (P2) → US3 (P3)

### Parallel Opportunities

- [P] tasks in Setup and Foundational can proceed concurrently
- Within US1/US2, model and contract tests marked [P] can run in parallel
- Different stories can be owned by different developers post-foundation

## Implementation Strategy

- MVP first: Complete US1 after Setup + Foundational
- Incremental delivery: Add US2, then US3, validating independently

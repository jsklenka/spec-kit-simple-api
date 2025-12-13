---

description: "Task list for Feature 002: Hello Custom Message"
---

# Tasks: Hello Custom Message

**Input**: Design documents from `/specs/002-hello-custom-message/`
**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/

**Tests**: Required per constitution principle III (Test-First). Contract tests MUST be written before implementation.

**Organization**: Single user story feature - tasks organized in test-first workflow.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (US1)
- Include exact file paths in descriptions

## Path Conventions

Single backend project structure (per plan.md):
- Source: `src/api/`, `src/config/`, `src/main.py`
- Tests: `tests/contract/`, `tests/integration/`
- Contracts: `specs/002-hello-custom-message/contracts/`

---

## Phase 1: Setup (Preparation)

**Purpose**: Validate existing infrastructure is ready for extension

- [X] T001 Verify existing FastAPI app runs successfully with `pytest` passing
- [X] T002 Review current `/hello` implementation in src/api/routes.py
- [X] T003 Confirm contracts/openapi.yaml and CHANGELOG.md are ready for update

---

## Phase 2: Foundational (No Changes Required)

**Purpose**: Core infrastructure validation - existing implementation already provides needed foundation

**✅ CHECKPOINT**: Existing infrastructure from Feature 001 provides:
- FastAPI application with routing
- Pydantic models (HelloResponse)
- Error handling middleware
- Test infrastructure (pytest + httpx)

**Status**: No foundational work needed - proceed to User Story 1

---

## Phase 3: User Story 1 - Custom Greeting Message (Priority: P1) 🎯 MVP

**Goal**: Add optional `name` query parameter to `/hello` endpoint for personalized greetings while maintaining 100% backward compatibility

**Independent Test**: 
- `GET /hello` returns `{"message": "Hello, world!"}` (backward compatibility)
- `GET /hello?name=Alice` returns `{"message": "Hello, Alice!"}`
- `GET /hello?name=` returns `{"message": "Hello, world!"}` (empty treated as missing)
- `GET /hello?name=<101 chars>` returns HTTP 422 validation error

### Tests for User Story 1 (Test-First Required) ⚠️

> **CRITICAL: Write these tests FIRST, verify they FAIL, then implement**

- [X] T004 [P] [US1] Add test_hello_with_name() in tests/contract/test_hello.py - verify personalized greeting
- [X] T005 [P] [US1] Add test_hello_backward_compatibility() in tests/contract/test_hello.py - verify no parameter works
- [X] T006 [P] [US1] Add test_hello_empty_name() in tests/contract/test_hello.py - verify empty string handling
- [X] T007 [P] [US1] Add test_hello_whitespace_trimming() in tests/contract/test_hello.py - verify leading/trailing space removal
- [X] T008 [P] [US1] Add test_hello_name_too_long() in tests/contract/test_hello.py - verify 422 error for >100 chars
- [X] T009 [US1] Add test_docs_shows_name_parameter() in tests/integration/test_docs.py - verify OpenAPI includes name param

**Checkpoint**: Run `pytest tests/contract/test_hello.py tests/integration/test_docs.py` - all new tests MUST FAIL

### Implementation for User Story 1

- [X] T010 [US1] Modify hello() function in src/api/routes.py to accept optional name query parameter with Query(None, max_length=100)
- [X] T011 [US1] Add conditional logic in hello() to return personalized message when name provided and stripped
- [X] T012 [US1] Add import statements (Optional, Query) to src/api/routes.py

**Checkpoint**: Run `pytest tests/contract/test_hello.py` - all tests MUST PASS

### Contract Updates for User Story 1

- [X] T013 [P] [US1] Update contracts/openapi.yaml to include name parameter definition with maxLength=100
- [X] T014 [P] [US1] Update contracts/openapi.yaml with response examples (default and personalized)
- [X] T015 [P] [US1] Update contracts/openapi.yaml version from 1.0.0 to 1.1.0
- [X] T016 [US1] Add v1.1.0 entry to contracts/CHANGELOG.md documenting the additive change

**Checkpoint**: User Story 1 complete - full test suite passes, contracts updated, backward compatible

---

## Phase 4: Polish & Validation

**Purpose**: Cross-cutting validation and documentation

- [X] T017 [P] Verify all tests pass: `pytest -v`
- [X] T018 [P] Verify performance: Run tests/integration/test_perf.py to confirm p95 < 500ms for /hello?name=X
- [X] T019 [P] Update specs/001-hello-health-docs/contracts/openapi.yaml to v1.1.0 (if shared contract)
- [X] T020 [P] Update specs/001-hello-health-docs/contracts/CHANGELOG.md with v1.1.0 entry
- [X] T021 Validate quickstart.md instructions: Start server, test endpoints manually
- [X] T022 Export runtime OpenAPI: `curl -s http://localhost:8000/openapi.json > specs/002-hello-custom-message/contracts/openapi.json`
- [X] T023 Visual verification: Open http://localhost:8000/docs and verify name parameter appears with correct constraints

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - validate existing state
- **Foundational (Phase 2)**: N/A - existing infrastructure sufficient
- **User Story 1 (Phase 3)**: Depends on Setup completion
  - Tests (T004-T009) → Implementation (T010-T012) → Contract Updates (T013-T016)
- **Polish (Phase 4)**: Depends on User Story 1 completion

### Task Dependencies Within User Story 1

**Test-First Workflow**:
1. **T004-T009** (Tests): All can run in parallel [P] - must be written first and FAIL
2. **T010-T012** (Implementation): Sequential execution required
   - T012 (imports) can be done alongside T010
   - T011 depends on T010 (function signature change)
3. **T013-T016** (Contracts): T013-T015 can run in parallel [P], T016 is independent
4. All implementation tasks depend on tests being written (but not yet passing)

**Critical Path**: T001 → T002 → T004-T009 (fail) → T010 → T011 → (tests pass) → T013-T016 → T017-T023

### Parallel Opportunities

**Within User Story 1**:
- **Test Creation** (T004-T009): All 6 tests can be written in parallel
- **Contract Updates** (T013-T015): openapi.yaml changes can be done in parallel
- **Polish Phase** (T017-T020, T023): Independent validation tasks can run in parallel

**Single Developer Sequential Path**:
1. Setup (T001-T003): ~15 min
2. Write tests (T004-T009): ~45 min
3. Verify tests fail: ~2 min
4. Implementation (T010-T012): ~20 min
5. Verify tests pass: ~2 min
6. Contract updates (T013-T016): ~20 min
7. Polish validation (T017-T023): ~30 min

**Total Estimated Time**: ~2.5 hours (single developer, sequential)

**With Parallelization** (2 developers):
- Developer 1: Tests (T004-T009) + Implementation (T010-T012)
- Developer 2: Contract updates (T013-T016) + Documentation
- **Total Time**: ~1.5 hours

---

## Parallel Example: User Story 1 Test Creation

```bash
# All 6 test functions can be written simultaneously in test_hello.py

# Terminal 1: Write T004-T005
# Terminal 2: Write T006-T007
# Terminal 3: Write T008-T009

# Then run all together:
pytest tests/contract/test_hello.py -v --tb=short
# Expected: 6 new tests FAIL (name parameter not yet implemented)
```

---

## Implementation Strategy

### MVP Scope (Minimum Viable Product)

Feature 002 has a single user story, so MVP = complete feature:
- ✅ User Story 1 (P1): Custom greeting with name parameter

**MVP Delivery**: After Phase 3 completion, feature is production-ready

### Incremental Delivery

**Release 1** (MVP - After Phase 3):
- `/hello?name=X` personalized greeting functional
- 100% backward compatible
- All tests passing
- Contracts updated to v1.1.0

**Release 2** (Polished - After Phase 4):
- Performance validated
- Documentation verified
- Runtime OpenAPI exported
- Visual confirmation in /docs

### Test Strategy

**Contract Tests** (tests/contract/test_hello.py):
- 5 new tests for name parameter behavior
- Covers: personalized, default, empty, whitespace, validation error
- Test-first: Written before implementation, must fail initially

**Integration Tests** (tests/integration/test_docs.py):
- 1 new test for OpenAPI documentation accuracy
- Verifies name parameter appears with correct constraints

**Performance Tests** (tests/integration/test_perf.py):
- Existing tests already cover `/hello` latency
- No new tests needed (name parameter shouldn't impact performance)

**Total New Tests**: 6 (5 contract + 1 integration)

---

## Task Summary

- **Total Tasks**: 23
- **Phase 1 (Setup)**: 3 tasks
- **Phase 2 (Foundational)**: 0 tasks (existing infrastructure)
- **Phase 3 (User Story 1)**: 13 tasks
  - Tests: 6 tasks (T004-T009)
  - Implementation: 3 tasks (T010-T012)
  - Contracts: 4 tasks (T013-T016)
- **Phase 4 (Polish)**: 7 tasks (T017-T023)

**Parallelizable Tasks**: 13 tasks marked [P]
**Sequential Tasks**: 10 tasks (dependencies on prior completion)

**Test Coverage**: 6 new tests covering all acceptance scenarios and edge cases from spec.md

# Test Environment

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness

---

## Python Version

| Source | Version |
|--------|---------|
| `pyproject.toml` (workspace) | `DIRECTLY_VERIFIED` (not archived) |

## Test Framework

| Framework | Version | Source |
|-----------|---------|--------|
| pytest | 9.2.0 | `.pytest_cache` metadata |
| Hypothesis | `DIRECTLY_VERIFIED` | Test imports |

## Test Discovery

| Path | Configuration |
|------|---------------|
| `router/tests/` | pytest default |
| `orchestrator/tests/` | pytest default |

## Fixtures

| Fixture | Source | Role |
|---------|--------|------|
| `conftest.py` | `NOT_AVAILABLE` | Shared test setup |

## Parametrization

| Mechanism | Source | Evidence |
|-----------|--------|----------|
| `@pytest.mark.parametrize` | `NOT_RECOGNIZED` | Static inspection found zero |
| `subTest` | `lifecycle.py` | One call site |
| Hypothesis `@given` | Test imports | Seven tests |

## Known Limitations

| Limitation | Evidence |
|------------|----------|
| No `conftest.py` archived | Workspace inspection |
| Fake Adapter tests only | Source inspection |
| No real Provider connectivity | Architecture principles |

---

**STOP.** This document is evidence inventory only. No test execution.

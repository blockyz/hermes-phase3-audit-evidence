# Test Environment

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Test Module Inventory

| Component | Count | Modules |
|-----------|-------|---------|
| Router tests | 9 | `test_e2e.py`, `test_grant_concurrency.py`, `test_hook_dispatch.py`, `test_hook_subprocess.py`, `test_integration.py`, `test_multiprocess.py`, `test_property_based.py`, `test_router.py`, `test_scheduler.py` |
| Orchestrator tests | 6 | `test_aggregation.py`, `test_durable_idempotency.py`, `test_execution_trace.py`, `test_orchestrator.py`, `test_real_scheduler_integration.py`, `test_reporting.py` |
| **Total** | **15** | |

## Production Module Inventory

| Component | Count |
|-----------|-------|
| Router production | 5 (`grants.py`, `registry.py`, `router.py`, `scheduler.py`, `hooks/pre_tool_call_enforce.py`) |
| Orchestrator production | 12 (`__init__.py`, `acceptance.py`, `accounting.py`, `aggregation.py`, `contracts.py`, `dag.py`, `integration.py`, `lifecycle.py`, `reporting.py`, `results.py`, `states.py`, `trace.py`) |
| **Total** | **17** |

## Configuration Files

| File | Status |
|------|--------|
| `pyproject.toml` | NOT_PRESENT_IN_EXPORT |
| `pytest.ini` | NOT_PRESENT_IN_EXPORT |
| `tox.ini` | NOT_PRESENT_IN_EXPORT |
| `setup.cfg` | NOT_PRESENT_IN_EXPORT |
| `conftest.py` | NOT_PRESENT_IN_EXPORT |
| `requirements*.txt` | NOT_PRESENT_IN_EXPORT |
| JUnit XML | NOT_PRESENT_IN_EXPORT |
| Complete pytest logs | NOT_PRESENT_IN_EXPORT |
| Coverage reports | NOT_PRESENT_IN_EXPORT |
| CI reports | NOT_PRESENT_IN_EXPORT |
| Hermes Desktop E3 evidence | NOT_PRESENT_IN_EXPORT |

## Test Framework Evidence

| Framework | Evidence Source | Status |
|-----------|-----------------|--------|
| pytest | `.pytest_cache` metadata | Cache evidence only, not runtime proof |
| Hypothesis | Test source imports | PRESENT_IN_EXPORT (property-based tests) |

## pytest Cache Evidence

| File | Purpose |
|------|---------|
| `.pytest_cache/v/cache/lastfailed` | Historical failure cache |
| `.pytest_cache/v/cache/nodeids` | Historical test enumeration |

**Note:** pytest cache files are historical discovery/failure cache evidence, not test-run reports.

---

**STOP.** This document is evidence inventory only. No test execution.

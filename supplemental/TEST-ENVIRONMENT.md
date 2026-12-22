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

## Hypothesis Property-Based Tests

**File:** `router/tests/test_property_based.py`

| Function | Decorator Line | max_examples |
|----------|---------------|-------------:|
| `test_classify_failure_all_status_codes` | 15 | 50 |
| `test_classify_failure_all_error_types` | 32 | 50 |
| `test_fallback_policy_all_categories` | 49 | 50 |
| `test_reservation_idempotency` | 68 | 20 |
| `test_capacity_ceiling` | 85 | 20 |
| `test_selected_model_satisfies_contract` | 102 | 20 |
| `test_evidence_state_affects_eligibility` | 119 | 20 |

**Total:** 7 `@given`-decorated functions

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

## pytest Cache Evidence

| File | Purpose |
|------|---------|
| `.pytest_cache/v/cache/lastfailed` | Historical failure cache |
| `.pytest_cache/v/cache/nodeids` | Historical test enumeration |

**Note:** pytest cache files are historical discovery/failure cache evidence, not test-run reports. Hypothesis source usage does not prove runtime availability.

---

**STOP.** This document is evidence inventory only. No test execution.

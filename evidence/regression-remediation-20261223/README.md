# Phase 3 Regression Remediation — 2026-12-23

## Summary

This remediation closes the identified regression-evidence defects:

1. **Hook Grant fixtures corrected** - Tests now register models in catalog/access_policy before testing RESERVED grant enforcement
2. **Durable Idempotency negative test added** - Direct test for CONSUMED -> RELEASED invalid transition
3. **Wrong-run identity coverage added** - Hook test verifies Grant consumption rejects mismatched session identity
4. **NORMAL policy coverage added** - Hook test verifies NORMAL model doesn't require Grant

## Changed Files

- `router/tests/test_hook_dispatch.py` - Added helper functions, corrected 6 tests, added 2 new tests
- `orchestrator/tests/test_durable_idempotency.py` - Added CONSUMED -> RELEASED negative test

## Test Results

- Tests collected: 339
- Tests passed: 339
- Tests failed: 0

## Base

- Previous evidence commit: `fc1b540a6b4469d07957340335a7c32896168ee2`

# Phase 3 Regression Remediation V2 — 2026-12-23

## Summary

This V2 remediation closes identified regression-evidence defects:

1. **Shadow Observer isolation fixed** - Hardcoded `E:/hermes` paths replaced with configurable `HERMES_ROUTER_DB` and `HERMES_SHADOW_LOG` environment variables
2. **Durable Idempotency negative test added** - Direct test for CONSUMED -> RELEASED invalid transition
3. **Code-source baseline established** - V2 workspace reconstructed from published snapshot `fc1b540`

## Changed Files

- `router/hooks/pre_tool_call_enforce.py` - Fixed Shadow Observer hardcoded paths (shadow_log_path, db_path)
- `orchestrator/tests/test_durable_idempotency.py` - Added CONSUMED -> RELEASED negative test

## Test Results

- Tests collected: 339
- Tests passed: 339
- Tests failed: 0

## Base

- Publication branch base: `6eeef26199734e0da8d19640a94ca1c216424ea1` (master HEAD)
- Code-source baseline: `fc1b540a6b4469d07957340335a7c32896168ee2` (published snapshot)

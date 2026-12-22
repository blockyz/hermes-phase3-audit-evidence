# Integration Boundary Map

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Orchestrator → Hook → Hermes Desktop Boundary

### Identity Fields

| Field | Created In | Passed to Hook | In Hook JSON | Hook Parses | Authenticated | Status |
|-------|------------|----------------|--------------|-------------|---------------|--------|
| `task_id` | `orchestrator/contracts.py::TaskContract` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `run_id` | `orchestrator/lifecycle.py` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `invocation_id` | `router/scheduler.py` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `reservation_id` | `router/grants.py::GrantAuthorization` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `session_id` | `router/hooks/pre_tool_call_enforce.py` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |

### Evidence Statuses

- `VERIFIED`: Actual caller-to-callee data flow inspected and confirmed
- `CONTRADICTED`: Claim contradicted by inspected source
- `NOT_ESTABLISHED`: No direct evidence from exported source
- `NOT_AVAILABLE_IN_EXPORT`: Required source absent from repository

### Hermes Desktop Registration

**Status:** `NOT_AVAILABLE_IN_EXPORT`

The actual Hermes Desktop Hook registration configuration is not present in this export. The boundary from Hook to Desktop runtime cannot be verified from available sources.

---

**STOP.** This map is evidence inventory only. No implementation or redesign.

# Integration Boundary Map

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Identity Flow Table

| Field | Created In | Forwarded | In Hook JSON | Hook Parses | Consumed | Authenticated | Status |
|-------|------------|-----------|--------------|-------------|----------|---------------|--------|
| `task_id` | `orchestrator/contracts.py::TaskContract` (line 217) | Orchestrator→Scheduler (line 221) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `run_id` | `orchestrator/lifecycle.py` (line 211) | Orchestrator→Scheduler (line 221) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `invocation_id` | `router/scheduler.py` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `reservation_id` | `router/grants.py::GrantAuthorization` | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `session_id` | Upstream origin NOT_ESTABLISHED | Hook reads (line 64) | VERIFIED (line 61) | VERIFIED (line 64) | Hook→Grant (lines 160, 212) | NOT_ESTABLISHED | VERIFIED (parsing only) |

## Source Line References

### Hook: `router/hooks/pre_tool_call_enforce.py`

- JSON stdin fields documented: line 2
- JSON read: line 61
- `session_id` extraction: line 64
- Handler forwarding: lines 77 and 79
- Grant consumption using `session_id` as `run_id`: lines 160 and 212
- Shadow `task_id` creation: line 226
- Shadow `run_id` derivation: line 227
- Scheduler call: line 271

### Orchestrator: `orchestrator/integration.py`

- `execute_task` entry: lines 211–212
- `task_id = contract.task_id`: line 217
- Scheduler invocation: line 221
- Reservation and IntegrationContext creation: lines 232–241

## Critical Distinctions

- **Orchestrator `TaskContract.task_id`** (line 217) is not Hook-generated Shadow `task_id` (line 226).
- **Orchestrator `run_id`** (line 211) is not Hook-derived `run_id=session_id` (line 227).
- **Hook reads `session_id`** from incoming JSON (line 61); upstream origin is NOT_ESTABLISHED.
- **Hook parsing `session_id`** (line 64) is verified; authentication is NOT_ESTABLISHED.
- **Internal invocation/reservation identifiers** do not prove delivery to Hook JSON.

## Hermes Desktop Registration

**Status:** `NOT_AVAILABLE_IN_EXPORT`

---

**STOP.** This map is evidence inventory only. No implementation.

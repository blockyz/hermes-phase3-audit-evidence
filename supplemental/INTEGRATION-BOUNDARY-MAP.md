# Integration Boundary Map

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Identity Flow Table

| Field | Declaration/Creation | Upstream Origin | Forwarding | In Hook JSON | Hook Parses | Consumed | Authenticated | Status |
|-------|---------------------|-----------------|------------|--------------|-------------|----------|---------------|--------|
| `task_id` | `orchestrator/contracts.py::TaskContract` field (line 73) | NOT_ESTABLISHED | `integration.py::execute_task` (line 218) → Scheduler (line 222) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `run_id` | `orchestrator/integration.py::execute_task` argument (line 213) | NOT_ESTABLISHED | `integration.py` → Scheduler (line 222) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `invocation_id` | `orchestrator/lifecycle.py` storage (line 192), UUID gen (lines 346–347) | `_get_or_create_invocation_id` (line 339) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `reservation_id` | `router/scheduler.py::create_reservation` (line 374) | Scheduler (line 360) | Orchestrator via `_get_or_create_reservation` (lines 233+) | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED | NOT_ESTABLISHED |
| `session_id` | Input field documented in Hook docstring (line 2) | NOT_ESTABLISHED | NOT_AVAILABLE_IN_EXPORT | Expected field: VERIFIED (line 2); actual runtime payload: NOT_ESTABLISHED | VERIFIED (lines 62, 65) | Handler forwarding: VERIFIED (lines 78, 80); Grant consumption: VERIFIED (lines 161, 213) | NOT_ESTABLISHED | VERIFIED (parsing/consumption only; authentication not established) |

## Source Line References

### Orchestrator TaskContract

**File:** `orchestrator/contracts.py`

- `TaskContract` declaration: line 70
- `task_id` field declaration: line 73
- Upstream creator: NOT_ESTABLISHED

**File:** `orchestrator/integration.py`

- `execute_task` declaration: line 212
- `run_id` argument: line 213
- `task_id = contract.task_id`: line 218
- Idempotency key construction: line 219
- Scheduler adapter call: line 222
- Reservation acquisition begins: line 233
- `IntegrationContext` construction: line 238

### Orchestrator run_id

**File:** `orchestrator/integration.py`

- `execute_task` receives `run_id` argument: line 213
- Upstream creator: NOT_ESTABLISHED

**File:** `orchestrator/lifecycle.py` (separate instance)

- Constructor `run_id` argument: line 178
- Assignment to `self.run_id`: line 182

**Note:** This separate lifecycle instance value is NOT established as identical to the `run_id` passed to `execute_task`.

### invocation_id

**File:** `orchestrator/lifecycle.py`

- Invocation ID storage: line 192
- `_get_or_create_invocation_id`: line 339
- UUID generation: lines 346–347

**Note:** Not created in `router/scheduler.py`. No evidence establishes delivery to Hook JSON.

### reservation_id

**File:** `router/scheduler.py`

- `create_reservation`: line 360
- Reservation ID generation: line 374

**File:** `orchestrator/integration.py`

- Receives returned reservation ID via `_get_or_create_reservation`: lines 233+

**File:** `orchestrator/lifecycle.py`

- Lifecycle reservation handling: lines 417–435

**Note:** `router/grants.py` implements `grant_id` issuance and consumption. It does not define a `GrantAuthorization` class or create `reservation_id`. Do not conflate `reservation_id` with `grant_id`.

### Hook exact source references

**File:** `router/hooks/pre_tool_call_enforce.py`

- JSON stdin read: line 62
- `session_id` extraction: line 65
- Handler forwarding: lines 78 and 80
- Grant consumption with `run_id=session_id`: lines 161 and 213
- Shadow task ID creation: line 227
- Shadow run ID derivation: line 228
- Shadow Scheduler invocation: line 272

## Critical Distinctions

- **Orchestrator `TaskContract.task_id`** (line 73) is not Hook-generated Shadow `task_id` (line 227).
- **Orchestrator `run_id`** (line 213) is not Hook-derived `run_id=session_id` (line 228).
- **Hook reads `session_id`** from incoming JSON (line 62); upstream origin is NOT_ESTABLISHED.
- **Hook parsing `session_id`** (line 65) is verified; authentication is NOT_ESTABLISHED.
- **`reservation_id`** (Scheduler line 374) is not `grant_id` (grants.py).
- **Internal invocation/reservation identifiers** do not prove delivery to Hook JSON.

## Hermes Desktop Registration

**Status:** `NOT_AVAILABLE_IN_EXPORT`

---

**STOP.** This map is evidence inventory only. No implementation.

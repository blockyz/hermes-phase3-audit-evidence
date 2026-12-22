# Integration Boundary Map

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness

---

## Orchestrator → Hook → Hermes Desktop

### 1. TaskContract Construction

| Source | Function | Role |
|--------|----------|------|
| `orchestrator/contracts.py` | `TaskContract` | Defines task identity and expected behavior |
| `orchestrator/lifecycle.py` | `TaskLifecycle` | Manages Task state transitions |

### 2. Hook Invocation

| Source | Function | Role |
|--------|----------|------|
| `router/hooks/pre_tool_call_enforce.py` | `pre_tool_call` | Enforces authorization before protected dispatch |
| `router/grants.py` | `GrantAuthorization` | Validates permission and atomic consumption |

### 3. Identity Fields

| Field | Source | Destination |
|-------|--------|-------------|
| `task_id` | `TaskContract` | Hook JSON input |
| `run_id` | `lifecycle.py` | Hook JSON input |
| `invocation_id` | `scheduler.py` | Hook JSON input |
| `reservation_id` | `grants.py` | Hook JSON input |
| `session_id` | `pre_tool_call_enforce.py` | Hook JSON input |

### 4. Hook JSON Input Construction

| Source | Line/Function | Evidence |
|--------|---------------|----------|
| `router/hooks/pre_tool_call_enforce.py` | `pre_tool_call` | `DIRECTLY_VERIFIED` |
| `router/grants.py` | `consume` | `DIRECTLY_VERIFIED` |

### 5. Trust Boundary

| Boundary | Source | Verification |
|----------|--------|--------------|
| Orchestrator → Hook | `pre_tool_call_enforce.py` | Source inspection |
| Hook → Hermes Desktop | `pre_tool_call` | `NOT_AVAILABLE` (Desktop registration not archived) |

---

## Missing Boundaries

| Boundary | Status | Reason |
|----------|--------|--------|
| Hermes Desktop Hook registration | `NOT_AVAILABLE` | Desktop configuration not archived |
| Real Provider connectivity | `NOT_VERIFIED` | Fake Adapter tests only |

---

**STOP.** This map is evidence inventory only. No implementation or redesign.

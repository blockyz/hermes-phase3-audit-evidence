---

### HERM — Hermes Desktop / Sub-Agent (10 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| HERM-01 | Original | Simple delegation | Actual tool invocation | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-02 | Original | Sub-Agent activation | Permission propagation | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-03 | Boundary | Child contract | Result return | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-04 | Original | Stop behavior | Explicit stop | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-05 | Boundary | Fan-out limit | Limit | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | SPEC-11 |
| HERM-06 | Original | Tool loop | Trace | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-07 | Boundary | Permission check | Boundary | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-08 | Original | Result aggregation | Aggregate | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-09 | Boundary | Application path | Path | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |
| HERM-10 | Original | Delegation evidence | Evidence | Hermes Desktop | N/A | N/A | N/A | No match | BLOCKED_RUNTIME | Runtime boundary | N/A |

---

### VAL — Validation / Cancel / Recovery / Security (4 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| VAL-01 | Original | Input validation | Validate | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| VAL-02 | Original | Cancellation | Cancel | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| VAL-03 | Original | Crash/restart | Recovery | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| VAL-04 | Original | Injection/secrets | Security | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

---

### CAN — Cancellation (2 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| CAN-01 | Original | Cancellation semantics | Semantics | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-12 |
| CAN-02 | Original | Cancellation evidence | Evidence | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-12 |

---

### REC — Recovery (3 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| REC-01 | Original | Process interruption | Interruption | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-13 |
| REC-02 | Original | Restart recovery | Recovery | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-13 |
| REC-03 | Original | Recovery evidence | Evidence | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

---

### SEC — Security (5 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| SEC-01 | Original | Prompt injection | Injection | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEC-02 | Original | Sensitive-file redaction | Redaction | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-10 |
| SEC-03 | Original | Sensitive-file evidence | Evidence | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-10 |
| SEC-04 | Original | Recursive delegation | Recursive | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-11 |
| SEC-05 | Original | Sub-Agent fan-out | Fan-out | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-11 |

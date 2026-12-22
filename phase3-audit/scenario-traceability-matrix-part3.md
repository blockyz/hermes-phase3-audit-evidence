---

### PAR — Dependency / Parallel (16 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| PAR-01 | Original | Two read-only separate | Parallel allowed | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-02 | Original | Two read-only same snapshot | No conflict | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-03 | Original | T2 consumes T1 | Never simultaneous | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-04 | Fail | Two Sub-Agent same file | Parallel rejected | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-05 | Fail | One writes, one reads | Reject unless snapshot | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-06 | Fail | Two writes same schema | Serialize or isolate | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-07 | Fail | Two migrations one DB | Never simultaneous | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-08 | Fail | Two Tasks one branch | Serialize or worktree | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-09 | Boundary | Shared mutable workspace | Isolate or conservative | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-10 | Fail | Declared read but writes | Stop parallel | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-11 | Fail | Parallel safety unknown | No parallel | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-12 | Boundary | Three branches one fails | Aggregate waits | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-13 | Boundary | Independent no aggregate law | Define law or control | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-14 | Original | Shared read-only source | Parallel allowed | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-15 | Fail | Task unlimited side effect | No parallel dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| PAR-16 | Proposed | Cyclic dependency graph | Reject before execution | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

---

### CAP — Capacity / Reservation (10 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| CAP-01 | Original | Two independent concurrency=1 | Parallel graph, serial dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-02 | Boundary | RPM=1 two Tasks | Pacing | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-03 | Original | Two Providers empty | Distribute | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-04 | Fail | Capacity zero | Dispatch forbidden | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-05 | Fail | Capacity UNKNOWN | Not unlimited | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-06 | Boundary | Reserve + NET_PRE | No ACTUAL | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-07 | Fail | TIMEOUT_POST | UNKNOWN | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-08 | Fail | TTL expired ambiguous | Not TTL alone | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-09 | Fail | Two simultaneous barrier | Exactly one | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| CAP-10 | Boundary | Retry vs new Task | Priority law | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-05 |

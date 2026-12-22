---

### UNK — UNKNOWN / Accounting (10 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| UNK-01 | Fail | Response lost | UNKNOWN until evidence | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-02 | Boundary | Late confirmation | Reconcile | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-03 | Boundary | Proof not executed | Release/retry | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-04 | Fail | No evidence arrives | UNKNOWN remains | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-06 |
| UNK-05 | Boundary | NO_USAGE | UNKNOWN, not zero | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-06 | Boundary | Only local estimate | ESTIMATED | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-07 | Boundary | Only reserve built | No consumption | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-08 | Boundary | Multiple Attempts different evidence | Sum without double-count | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-09 | Original | Two parallel 5 and 8 seconds | Total ~8 seconds | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| UNK-10 | Original | Agentic + subagent + retry | All tokens once | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

---

### AGG — Acceptance / Aggregation / Reporting (12 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| AGG-01 | Original | Simple calculation | Answer 391 | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-02 | Original | Two mandatory Tasks | Complete in order | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-03 | Boundary | Optional Task fails | Partial report | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-07 |
| AGG-04 | Fail | Missing file chain | T2 blocked | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-05 | Fail | Two contradictory outputs | Report conflict | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-06 | Fail | Acceptance evidence missing | Not accepted | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-07 | Original | Full report request | Trace-based | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-08 | Boundary | Admin/User visibility | Boundary | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-08 |
| AGG-09 | Fail | Conflicting task instructions | Report | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-10 | Original | Retention | Duration | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-09 |
| AGG-11 | Boundary | Partial completion | Access | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| AGG-12 | Fail | Unverified output | Retention | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

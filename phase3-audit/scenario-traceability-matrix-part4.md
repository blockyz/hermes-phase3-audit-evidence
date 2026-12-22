---

### ATT — Attempt / Retry / Fallback (25 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| ATT-01 | Original | OK | One successful Attempt | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-02 | Fail | RATE before dispatch | Queue or fallback | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-03 | Fail | QUOTA | Do not retry same Route | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-04 | Fail | DOWN | Recovery limited | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-05 | Boundary | NET_PRE | Retry safe limited | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-06 | Fail | TIMEOUT_POST | UNKNOWN, no auto retry | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-06 |
| ATT-07 | Fail | BAD | Classify, Contract preserved | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-08 | Fail | Missing file read | Tool error separate | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-09 | Fail | REJECT | Acceptance rejection | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-10 | Original | DOWN then OK | New Attempt, same Contract | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-11 | Fail | DOWN no fallback | Explicit final state | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-12 | Fail | All Routes fail | Report failure | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-13 | Boundary | Same idempotency key twice | One record | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-14 | Fail | Same key different content | Conflict error | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-15 | Boundary | Same key two quota | No interference | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-16 | Fail | Invalid transition | Reject | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-17 | Original | One retry | Separate ID, route, time | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-18 | Original | Two Routes one Task | Constant acceptance | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-19 | Proposed | RATE always | Retry budget exhausted | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-03 |
| ATT-20 | Proposed | Old response after fallback | Do not reapply | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-21 | Proposed | Agentic half-changed | Fallback aware | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-22 | Proposed | Stream cut mid-response | Partial not accepted | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-23 | Proposed | Context full step 5 | Classified error | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-24 | Proposed | Error no status code | Classifier no crash | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| ATT-25 | Proposed | QUARANTINED or RATE_LIMITED | Never dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

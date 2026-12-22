---

### SEL — Route Selection / Execution Mode (12 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| SEL-01 | Original | Simple code | Suitable model ONE_SHOT | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-02 | Original | Search and fix | Route with tool/context AGENTIC | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-03 | Original | Multi-task Job | Each Task suitable Route | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-04 | Boundary | Two models one Provider | Two independent Routes | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-05 | Fail | Strongest no tool | Exclude before ranking | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-06 | Boundary | Weak free, better delayed | Not availability alone | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-01 |
| SEL-07 | Fail | Capability UNKNOWN | Conservative or abstain | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-08 | Boundary | Input larger than context | No dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-09 | Original | Agentic multi-step | Task identity stable | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-10 | Original | Three ONE_SHOT | Separate then aggregate | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-11 | Original | Plan then implement | HYBRID with phases | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| SEL-12 | Fail | Unsupported combination | No dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

---

### LIM — Provider Limits / One-shot (13 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| LIM-01 | Boundary | 1 RPM multi-call | Incompatibility before dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-02 |
| LIM-02 | Original | Same limit one-call | ONE_SHOT same Contract | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-03 | Fail | Needs tool, no tool | No one-shot imposed | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-04 | Boundary | Only Agentic 1 RPM | Pacing or stop | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-02 |
| LIM-05 | Original | Other Provider Agentic | Select with capability | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-06 | Original | Decomposable | Decompose with cost | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-07 | Fail | Artificial decomposition | No decomposition | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-08 | Fail | ONE_SHOT + REJECT | Acceptance failure | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-09 | Fail | RATE repeatedly | No blind retry | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-10 | Boundary | Two models one Provider RPM | Limit per Route | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-11 | Proposed | TPM not RPM | Control before dispatch | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| LIM-12 | Proposed | RATE with Retry-After | Do not send early | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | SPEC-04 |
| LIM-13 | Proposed | Daily quota reset | Remove then return | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

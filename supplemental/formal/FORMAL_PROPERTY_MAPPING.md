# Formal Property Mapping

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Primary TLA+ Models and Invariants

| Model | .tla File | .cfg File | Active Invariant | Status |
|-------|-----------|-----------|------------------|--------|
| Routing Eligibility | `routing_eligibility.tla` | `routing_eligibility.cfg` | `SelectedModelEligible` | CHECKED_PASS |
| Contract-Preserving Fallback | `contract_preserving_fallback.tla` | `contract_preserving_fallback.cfg` | `FallbackPreservesContract` | CHECKED_PASS |
| Resource Reservation Safety | `resource_reservation_safety.tla` | `resource_reservation_safety.cfg` | `CapacityRespected` | CHECKED_PASS |
| Candidate Authorization Lifecycle | `candidate_authorization_lifecycle.tla` | `candidate_authorization_lifecycle.cfg` | `EligibleCandidatesValid` | CHECKED_PASS |

## TLC Evidence

| Model | Generated | Distinct | Output Depth | Manifest Depth |
|-------|----------:|---------:|-------------:|---------------:|
| Routing Eligibility | 823 | 168 | 9 | 0 |
| Contract-Preserving Fallback | 189 | 33 | 9 | 0 |
| Resource Reservation Safety | 14,633 | 4,673 | 9 | 0 |
| Candidate Authorization Lifecycle | 241 | 64 | 9 | 0 |

**Depth discrepancy:** Captured output records depth 9. Final run manifest records depth 0.

## Additional Invariants

Additional invariants defined in `.tla` files but not enabled in `.cfg` files are classified as `NOT_CHECKED`.

## Evidence Statuses

- `CHECKED_PASS`: Enabled in `.cfg`, identified in run manifest, supported by captured output
- `NOT_CHECKED`: Defined in `.tla` but not enabled in `.cfg`
- `NOT_ESTABLISHED`: Cannot be verified from available sources

---

**STOP.** This mapping is evidence inventory only. No TLC execution.

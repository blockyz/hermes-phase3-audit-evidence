# Formal Property Mapping

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## All 17 Invariants by Model

### Routing Eligibility

| Invariant | Defined in .tla | Enabled in .cfg | In Manifest | Supported by Output | Status |
|-----------|-----------------|-----------------|-------------|---------------------|--------|
| `SelectedModelEligible` | YES | YES | YES | YES (depth 9) | NOT_ESTABLISHED |
| `NoUnauthorizedSelected` | YES | NO | NO | NO | NOT_CHECKED |
| `RegistrationNotEligibility` | YES | NO | NO | NO | NOT_CHECKED |

### Contract-Preserving Fallback

| Invariant | Defined in .tla | Enabled in .cfg | In Manifest | Supported by Output | Status |
|-----------|-----------------|-----------------|-------------|---------------------|--------|
| `CapabilityImmutable` | YES | NO | NO | NO | NOT_CHECKED |
| `ModeImmutable` | YES | NO | NO | NO | NOT_CHECKED |
| `FallbackPreservesContract` | YES | YES | YES | YES (depth 9) | NOT_ESTABLISHED |
| `NoFallbackWithoutFailure` | YES | NO | NO | NO | NOT_CHECKED |
| `FallbackChangesModel` | YES | NO | NO | NO | NOT_CHECKED |

### Resource Reservation Safety

| Invariant | Defined in .tla | Enabled in .cfg | In Manifest | Supported by Output | Status |
|-----------|-----------------|-----------------|-------------|---------------------|--------|
| `CapacityRespected` | YES | YES | YES | YES (depth 9) | NOT_ESTABLISHED |
| `IdempotencyKeyUnique` | YES | NO | NO | NO | NOT_CHECKED |
| `ValidStateTransitions` | YES | NO | NO | NO | NOT_CHECKED |
| `UnknownOutcomeTracked` | YES | NO | NO | NO | NOT_CHECKED |

### Candidate Authorization Lifecycle

| Invariant | Defined in .tla | Enabled in .cfg | In Manifest | Supported by Output | Status |
|-----------|-----------------|-----------------|-------------|---------------------|--------|
| `RegistrationNotEligible` | YES | NO | NO | NO | NOT_CHECKED |
| `ActivationRequiresAuthorization` | YES | NO | NO | NO | NOT_CHECKED |
| `RetiredNotEligible` | YES | NO | NO | NO | NOT_CHECKED |
| `EligibleCandidatesValid` | YES | YES | YES | YES (depth 9) | NOT_ESTABLISHED |
| `NoInvalidTransitionToAuthorized` | YES | NO | NO | NO | NOT_CHECKED |

## TLC Evidence

| Model | Generated | Distinct | Output Depth | Manifest Depth |
|-------|----------:|---------:|-------------:|---------------:|
| Routing Eligibility | 823 | 168 | 9 | 0 |
| Contract-Preserving Fallback | 189 | 33 | 9 | 0 |
| Resource Reservation Safety | 14,633 | 4,673 | 9 | 0 |
| Candidate Authorization Lifecycle | 241 | 64 | 9 | 0 |

**Depth discrepancy:** Captured output records depth 9. Final run manifest records depth 0.

## Source/Output Linkage Status

- Four `.cfg` hashes match their manifest values.
- Four `.tla` hashes do NOT match their manifest values.
- Four `*_output.txt` hashes do NOT match their manifest values.

The current evidence does NOT establish that the successful output files correspond to the currently committed `.tla` sources.

## Evidence Statuses

- `NOT_ESTABLISHED`: Successful output exists but source/output hash linkage to current models is unresolved
- `NOT_CHECKED`: Defined in `.tla` but not enabled in `.cfg`
- `CHECKED_PASS`: Not claimed while source/output linkage is unresolved

---

**STOP.** This mapping is evidence inventory only. No TLC execution.

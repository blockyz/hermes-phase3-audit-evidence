# Phase 3 TLA+ / TLC Execution Summary

**Date:** 2026-12-21  
**TLC Version:** 2026.12.16.022133  
**Java:** 21.0.13.1+2 (Eclipse Temurin)

---

## Model Execution Results

### 1. routing_eligibility

**Active Invariant:** `SelectedModelEligible`

**Results:**
- 823 states generated
- 168 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Status: NOT_ESTABLISHED** (source/output hash linkage unresolved)

### 2. contract_preserving_fallback

**Active Invariant:** `FallbackPreservesContract`

**Results:**
- 189 states generated
- 33 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Status: NOT_ESTABLISHED** (source/output hash linkage unresolved)

### 3. resource_reservation_safety

**Active Invariant:** `CapacityRespected`

**Results:**
- 14,633 states generated
- 4,673 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Status: NOT_ESTABLISHED** (source/output hash linkage unresolved)

### 4. candidate_authorization_lifecycle

**Active Invariant:** `EligibleCandidatesValid`

**Results:**
- 241 states generated
- 64 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Status: NOT_ESTABLISHED** (source/output hash linkage unresolved)

---

## Source/Output Linkage Status

- Four `.cfg` hashes match their manifest values.
- Four `.tla` hashes do NOT match their manifest values.
- Four `*_output.txt` hashes do NOT match their manifest values.

The current evidence does NOT establish that the successful output files correspond to the currently committed `.tla` sources.

## Depth Discrepancy

Captured TLC output records depth 9 for all four models. Final run manifest records depth 0. This is a manifest/output metadata discrepancy.

## Additional Invariants

13 additional invariants defined in `.tla` files but not enabled in `.cfg` files are classified as `NOT_CHECKED`.

---

**STOP.** This summary is evidence inventory only. No TLC execution.

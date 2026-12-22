# Phase 3 TLA+ / TLC Execution Summary

**Date:** 2026-12-21  
**TLC Version:** 2026.12.16.022133  
**Java:** 21.0.13.1+2 (Eclipse Temurin)

---

## Model Execution Results

### 1. routing_eligibility

**Invariant Checked:** `SelectedModelEligible` (active in `.cfg`)

**Results:**
- 823 states generated
- 168 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Result: PASS** ✅

### 2. contract_preserving_fallback

**Invariant Checked:** `FallbackPreservesContract` (active in `.cfg`)

**Results:**
- 189 states generated
- 33 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Result: PASS** ✅

### 3. resource_reservation_safety

**Invariant Checked:** `CapacityRespected` (active in `.cfg`)

**Results:**
- 14,633 states generated
- 4,673 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Result: PASS** ✅

### 4. candidate_authorization_lifecycle

**Invariant Checked:** `EligibleCandidatesValid` (active in `.cfg`)

**Results:**
- 241 states generated
- 64 distinct states found
- Output depth: 9
- Manifest depth: 0
- **Result: PASS** ✅

---

## Depth Discrepancy

Captured TLC output records depth 9 for all four models. Final run manifest records depth 0. This is a manifest/output metadata discrepancy.

## Additional Invariants

Additional invariants defined in `.tla` files but not enabled in `.cfg` files are classified as `NOT_CHECKED`.

---

**STOP.** This summary is evidence inventory only. No TLC execution.

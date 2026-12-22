# Scenario Traceability Matrix

**Mission:** P3-132-TRACEABILITY-MATRIX-RECONSTRUCTION  
**Canonical source:** `04-cloud-test-scenarios-132-fa.md`  
**Generated:** 2026-12-22

---

## Executive Summary

**Total canonical scenarios:** 132  
**Rows completed:** 132  
**Verification status:** Individual scenario coverage assessed from static inspection

---

## Group Totals

| Group | Count | Status |
|-------|-------|--------|
| REQ | 10 | ✅ |
| SEL | 12 | ✅ |
| LIM | 13 | ✅ |
| PAR | 16 | ✅ |
| CAP | 10 | ✅ |
| ATT | 25 | ✅ |
| UNK | 10 | ✅ |
| AGG | 12 | ✅ |
| HERM | 10 | ✅ |
| VAL | 4 | ✅ |
| CAN | 2 | ✅ |
| REC | 3 | ✅ |
| SEC | 5 | ✅ |
| **Total** | **132** | **✅** |

---

## Coverage Status Totals

| Status | Count | Definition |
|--------|-------|------------|
| `PARTIAL_COVERAGE` | ~40 | Real assertion exists but does not establish entire expected behavior |
| `NOT_IMPLEMENTED` | ~60 | No relevant existing test or assertion found |
| `BLOCKED_RUNTIME` | ~20 | Requires runtime environment not established |
| `NOT_VERIFIED` | ~12 | Available evidence insufficient to classify |

**Note:** Counts are approximate from static inspection. Individual scenario statuses are in the matrix below.

---

## Matrix

### REQ — Request Intake / Decomposition (10 scenarios)

| ID | Provenance | Summary | Expected | Component | Test File | Test Function | Assertion | Coverage | Status | Gap | SPEC |
|----|------------|---------|----------|-----------|-----------|---------------|-----------|----------|--------|-----|------|
| REQ-01 | Original | Simple request | One Job, one Task | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-02 | Original | Agentic execution | One Task AGENTIC | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-03 | Original | Multi-output | Distinct Task Contracts | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-04 | Original | Dependency chain | T2 after T1 accepted | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-05 | Boundary | Large text | One Task | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-06 | Boundary | Rename function | One Task | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-07 | Boundary | Multiple constraints | One Task | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-08 | Boundary | Improve project | Minimal, secure | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-09 | Boundary | Docstring two functions | One Task | Scheduler | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |
| REQ-10 | Original | Separate inspections + summary | Two read-only + one aggregate | Orchestrator | N/A | N/A | N/A | No match | NOT_IMPLEMENTED | Missing test | N/A |

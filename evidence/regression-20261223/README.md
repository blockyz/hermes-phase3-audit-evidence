# Phase 3 Regression Evidence — 2026-12-23

## Overview

This evidence package contains the complete, reproducible test execution artifacts from the isolated validation workspace `E:\hermes-test\phase3-validation-20261222`.

## Key Results

- **Tests collected**: 338
- **Tests passed**: 338
- **Tests failed**: 0
- **Primary categories reconciled**: YES (sum = 338)

## Directory Structure

- `source-snapshot/` — Production and test source files (SHA-256 verified)
- `collection/` — Test collection output
- `run/` — Test execution output and JUnit XML
- `reconciliation/` — Test ledger and category summary
- `audit/` — Grant semantics, Durable Idempotency, Guard-removal, Isolation audits
- `hashes/` — SHA-256 manifest
- `security/` — Redaction summary

## Reproduction

An independent reviewer can verify the reconciliation by:

1. Parsing `run/phase3-regression-final.xml` to extract all `<testcase>` elements
2. Counting testcase elements (must equal 338)
3. Running `reconciliation/reconcile.py` to regenerate the test ledger
4. Verifying primary category counts sum to 338

## Evidence Status

| Item | Status |
|------|--------|
| Full suite passed | ✓ |
| Category counts reconciled | ✓ |
| Grant semantics proven | 1/6 |
| Durable negative transition | ✓ |
| Guard-removal verification | BLOCKED |
| Child-process isolation | ✓ |

## Provenance

- **Base commit**: 70ab7e5de052e13e062ead546e107fb70e0b398c
- **Execution workspace**: E:\hermes-test\phase3-validation-20261222
- **Python**: 3.14.9
- **pytest**: 9.2.0
- **Hypothesis**: 6.177.1

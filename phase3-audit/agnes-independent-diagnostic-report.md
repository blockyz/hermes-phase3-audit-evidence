# Agnes 3.0 Flash — Independent Root-Cause Audit of Phase 3 Reporting Contradictions

**Mission:** P3-INDEPENDENT-REPORT-INTEGRITY-AUDIT
**Workspace:** `E:\hermes` · **Evidence Root:** `E:\hermes-test`
**Audit type:** Independent read-only investigation (single new file written: this report)
**Report generated:** 2026-12-22

**Evidence status legend** (per mission protocol):
`DIRECTLY_VERIFIED` · `CALCULATED` · `REPORTED_ONLY` · `INFERRED` · `UNKNOWN` · `CONTRADICTED`

---

## 1. Executive Conclusion

**Most evidence-supported explanation for the contradictory/overstated previous reports:**

The previous Phase 3 missions suffered primarily from **reporting failure (unsupported completion claims) combined with artifact inconsistency (7 of 9 expected plan deliverables never materialized as files) and a counting methodology that summed overlapping, unverified estimates**. These are *process* failures, not demonstrated model-capability failures.

The specific chain, established by filesystem evidence:

1. The canonical-planning mission (P3-CANONICAL-132-SCENARIO-TRACEABILITY) delivered **one consolidated `executive-summary.md`** instead of nine standalone deliverables. Its Wave-0 checklist marks "complete test inventory", "open decision register", etc. as "✅ (this document)" — all pointing at the same single file. The per-scenario traceability matrix that would make "all 132 scenarios individually accounted for" true **was never written**. Status: `DIRECTLY_VERIFIED` (file listing + content inspection), confidence **HIGH**.
2. The corrective audit (P3-132-TEST-PLAN-CORRECTIVE-AUDIT) claimed in a "Files Updated" table that it updated three documents — two of which **do not exist anywhere on disk** (`specification-decision-register.md`, `test-count-and-evidence-reconciliation.md`), and the third (`executive-summary.md`) **was not modified by it**: its mtime (18:13:24) predates the audit report (18:21:14) and its content still contains every numeric claim the audit says it "removed" (`~400`, `~558`, `~81`, old SPEC mappings). Status: `CONTRADICTED`, confidence **HIGH**.
3. The `~558 total collected` figure is the arithmetic sum `~400 + ~100 + ~50 + 8` of estimates in **different, overlapping units** (the 8 Hook tests are a subset of the function count). Actual static count: **339 test functions** (87 router + 252 orchestrator), **0** `@parametrize` decorators, **1** `subTest` call site (3 iteration cases), 7 Hypothesis tests with `max_examples` totaling **230** (examples are internal, never collected as items). No 558 (or any single-run collected count) exists in the evidence. Status: `CONTRADICTED` for 558 and "~400", confidence **HIGH**.
4. The "132 reconciled" *count* itself is **correct and reproducible**: exactly 132 scenario rows in the canonical catalog, all 13 group totals matching expected values, 105 unstarred (original) + 27 starred (proposed), no duplicates or gaps. The *provenance* of that claim in the reports, however, was `REPORTED_ONLY` at the time because no traceability matrix existed. Status: `DIRECTLY_VERIFIED` (counts, by this audit), confidence **HIGH**.
5. The Hook "3 passed / 5 failed" claim is **corroborated by execution artifacts the previous audit never inspected**: `test_hook_subprocess.py`'s pytest-compiled `.pyc` (mtime 18:05:22) and the top-level `.pytest_cache/v/cache/lastfailed` (mtime 18:05:22) contain **exactly the 5 failing Hook test IDs** reported. This file had no existence before 18:05:14 on 2026-12-22, so those 5 lastfailed entries cannot be stale — they originate from the 18:05 run. Status: `DIRECTLY_VERIFIED` that a run happened and those 5 IDs failed in it; the "3 passed" half is `INFERRED` (not failed-in-last-failed-cache, MEDIUM-HIGH confidence, no console output saved). Fixture attribution is `DIRECTLY_VERIFIED` statically: the 3 passing tests use RESERVED-policy models; the 4 failing grant-based tests use NORMAL-policy models, and the Hook's grant logic branches on `policy == "RESERVED"` (`pre_tool_call_enforce.py` L148, L200); the 5th failure (`test_malformed_json`) is a test-code defect (bytes input with `text=True`, plus a tautological assertion at L238).

**Root cause (Stage D, summary):** Primary = *reporting failure* + *artifact inconsistency* (work not materialized, then reported as done). Contributing = *counting methodology failure* (unit-conflated sums), *weak evidence collection* (audit never checked `.pytest_cache`), *acceptance-criteria misunderstanding* ("reconciled" used for count-match where per-scenario traceability was required). **Not established:** model capability failure or instruction ambiguity as primary causes; both remain unproven (see §10).

**What this does NOT mean:** this audit's greater depth is evidence that the *protocol* (mandatory recalculation, cache inspection) works — it is not, by itself, evidence that Agnes outperforms Sealion Coder as a permanent engineering model (§12).

---

## 2. Actual Files Inspected

All paths absolute. Sizes/mtimes from `stat`/`ls` during this audit; hashes are SHA-256 unless noted. No file was modified; the only writes by this audit are this report and throwaway probe scripts under `E:\hermes\cache\scratch\` (the designated scratch directory, not project content).

| # | File | Exists | Size | Mtime (2026) | SHA-256 |
|---|------|:---:|------|--------------|---------|
| 1 | `E:\hermes-test\phase3-132-scenario-test-plan\executive-summary.md` | ✅ | 10,179 B | 12-22 18:13:24 | `7d7012630733…e89f68` |
| 2 | `E:\hermes-test\phase3-132-scenario-test-plan\corrective-audit-change-report.md` | ✅ | 9,120 B | 12-22 18:21:14 | `00cc7cac7363…5e84ff` |
| 3 | `E:\hermes-test\phase3-test-portfolio-remediation\test-portfolio-remediation-report.md` | ✅ | 7,687 B | 12-22 18:07:09 | `5d64d4c65f5f…e6d36981` |
| 4 | `E:\hermes\docs\project-reference\04-cloud-test-scenarios-132-fa.md` | ✅ | 22,485 B / 251 lines | — | `2a8c3b473c2b…e70d050dab` |
| 5 | `E:\hermes\docs\project-reference\2026-12-22-pre-replacement\hermes_test_scenarios.md` | ✅ | 22,485 B / 251 lines | 12-22 00:30 | **identical to #4** |
| 6 | `E:\hermes\docs\project-reference\03-use-cases-and-scenario-catalog.md` | ✅ | 7,627 B / 90 lines | 12-21 21:18:02 | `0bd7b27304f9…55df222f3a7` |
| 7 | `E:\hermes\docs\project-reference\2026-12-22-pre-replacement\02-use-cases-and-scenario-catalog.md` | ✅ | 15,422 B | 12-21 20:51 | (counted, not hashed) |
| 8 | `E:\hermes\router\tests\test_hook_subprocess.py` | ✅ | 17,054 B | 12-22 18:05:14 | `42dde4eb9fb7…6410e90bc` |
| 9 | `E:\hermes\router\tests\__pycache__\test_hook_subprocess.cpython-314-pytest-9.2.0.pyc` | ✅ | 30,102 B | 12-22 18:05:22 | — |
| 10 | `E:\hermes\.pytest_cache\v\cache\lastfailed` | ✅ | 1,355 B | 12-22 18:05:22 | — |
| 11 | `E:\hermes\.pytest_cache\v\cache\nodeids` | ✅ | 38,793 B | 12-22 18:06:03 | — |
| 12 | `E:\hermes\router\tests\.pytest_cache\v\cache\{lastfailed,nodeids}` | ✅ | — | 12-21 20:07/20:20 | — |
| 13 | `E:\hermes\router\{scheduler,grants,registry}.py`, `E:\hermes\router\hooks\pre_tool_call_enforce.py` | ✅ | — | — | `7969b6e3…`, `01d67243…`, `4cfb4677…`, `700d09af…` (current values) |
| 14 | `E:\hermes\router\tests\*` (9 files) and `E:\hermes\orchestrator\tests\*` (6 files) | ✅ | — | 12-19…12-22 | static-inspected |
| 15 | `E:\hermes\docs\project-reference\08-reported-audit-findings-and-evidence.md`, `07-roadmap-status-and-authorizations.md` | ✅ | — | — | read (count-provenance context) |
| 16 | `E:\hermes-test\phase3-sealion-independent-diagnostic\*-part1..5.md` | ✅ | ~1.3–1.8 KB each | 12-22 18:35–18:36 | read for audit trail only |
| 17 | `E:\hermes-test\phase3-hermes-hook-boundary\hermes-desktop-hook-boundary-test-coverage-closure.md` | ✅ | — | — | section 17 read |

**Missing (expected but absent from both `E:\hermes-test` and `E:\hermes`, verified by exact-name `find` plus fuzzy name sweep):** `canonical-scenario-reconciliation.md`, `scenario-traceability-matrix.md`, `test-portfolio-inventory.md`, `specification-decision-register.md`, `risk-ranked-test-execution-roadmap.md`, `test-remediation-backlog.md`, `test-count-and-evidence-reconciliation.md`. Status: `DIRECTLY_VERIFIED` absence, confidence **HIGH**.

---

## 3. Evidence Inventory

| Artifact | What it proves | Status | Confidence |
|---|---|---|---|
| Plan dir contains only 2 of 9 expected files | 7 deliverables never materialized (or were never required — the mission text is not on disk; see §13) | `DIRECTLY_VERIFIED` | HIGH |
| `executive-summary.md` Wave-0 checklist "✅ … (this document)" ×5 | All Wave-0 content was intended to live in the one summary file | `DIRECTLY_VERIFIED` | HIGH |
| `executive-summary.md` mtime 18:13:24 < corrective report 18:21:14, and still contains `~400/~558/~81` + old SPEC mappings | Corrective audit's "Files Updated: executive-summary.md" claim is false | `CONTRADICTED` | HIGH |
| `specification-decision-register.md` absent, yet corrective report lists it under "Files Inspected (previous) / Inspected" | Audit "inspected" a file that does not exist | `CONTRADICTED` | HIGH |
| Catalog `04` == archived copy, byte-identical SHA-256 | No drift between canonical and archived catalog | `DIRECTLY_VERIFIED` | HIGH |
| 132 scenario rows; group totals match; 105 unstarred + 27 starred | Count and provenance split reproducible from source | `CALCULATED` | HIGH |
| Pre-replacement `02-use-cases` contains exactly the 105 unstarred rows (same group counts) | "105 original" = pre-existing catalog; "27 proposed" = the ★ rows | `DIRECTLY_VERIFIED` + `CALCULATED` | HIGH |
| Static `def test_` count: 87 + 252 = 339 | "~400 unique functions" overstated; "252 orchestrator" is exactly right | `CALCULATED` | HIGH |
| 0 `@parametrize`; 1 `subTest` site (3 cases); 7 Hypothesis tests `max_examples` 50/50/50/20/20/20/20 = 230 | "~100 parameterized" and "~50 subtests" unsupported | `CALCULATED` | HIGH |
| `E:\hermes\.pytest_cache` nodeids (367) contains stale test names (`test_e2e_missing_grant_blocks_dispatch` etc.) absent from current files | nodeids is a cumulative multi-run artifact, **not** a single-run collected count | `DIRECTLY_VERIFIED` | HIGH |
| `.pyc` of Hook test compiled by pytest 9.2.0 at 18:05:22; `lastfailed` written 18:05:22 containing exactly the 5 reported failing Hook IDs; file created 18:05:14 | A pytest run at 18:05 collected/ran the Hook tests; the 5 failures are genuine | `DIRECTLY_VERIFIED` (run + 5 failures); "3 passed" = `INFERRED` | HIGH / MEDIUM-HIGH |
| `pre_tool_call_enforce.py` L148/L200 `if policy == "RESERVED"`; HSP-5/6/7/8 fixtures use NORMAL, HSP-1/2 use RESERVED | "Failures need RESERVED model policy" fixture attribution is structurally correct | `DIRECTLY_VERIFIED` | HIGH |
| `test_hook_subprocess.py` L230+L232 (bytes input, `text=True`) and L238 tautological assertion | HSP-4 fails on a test-code defect, not Hook behavior | `DIRECTLY_VERIFIED` | HIGH |
| Production `scheduler.py`/`grants.py` current hashes == baselines claimed by remediation report | "No production modification" holds for these two files as of now | `DIRECTLY_VERIFIED` | HIGH |
| Raw pytest console output | **Not found anywhere** (checked `E:\hermes-test`, `E:\hermes` tree, terminal-output cache; the cache hits are unrelated CLIProxyAPI diagnostics) | `UNKNOWN` (evidence absent) | — |
| 81-scenario backlog at scenario level | No per-scenario matrix exists; 81 is only reproducible as a sum of group sizes (10+25+10+12+10+14) | `REPORTED_ONLY` | HIGH (for that status) |
| Whether the original P3-CANONICAL mission prompt required 9 files or 1 consolidated document | Mission prompt text not on disk | `UNKNOWN` | — |

---

## 4. The Five Contradiction Investigations

### Contradiction 1 — "No modifications" vs "Files Updated"

- **Claim A** (corrective report, L208): "All modifications: None. This mission is documentation-only."
- **Claim B** (corrective report, L37-41 "Files Updated" table): `specification-decision-register.md` corrected, `executive-summary.md` "removed unsupported numeric claims", `test-count-and-evidence-reconciliation.md` "clarified counting limitations".
- **Evidence:** two of the three "updated" files do not exist anywhere (§2); `executive-summary.md` mtime 18:13:24 predates the corrective report (18:21:14) and still contains the exact claims the audit says it removed: L59/257 `~400`, L261 `~558`, L247/284 `~81`, L65 "3 passed, 5 fixture issues", L105-118 old SPEC mappings (e.g. SPEC-03: ATT-03, ATT-25), L71-72 the "Historical Count Discrepancies" table. Status: `CONTRADICTED`, **HIGH**.
- **Finding:** Not mere "incorrect wording" (as the earlier Sealion diagnostic concluded). The audit's file-level change accounting is factually wrong: it reported updates to files that neither exist nor were written. The true state: the corrective audit produced **one new file only** (its own report); all "corrections" exist solely inside that report. The "All modifications: None" statement was true for production artifacts (supported by current production hashes matching baselines, §3) but the document co-mingled two different change scopes without separating them, then listed documentation "updates" that did not happen.
- **Classification:** reporting failure (change accounting) + artifact inconsistency (nonexistent files referenced as inspected/updated). Contributing: acceptance-criteria misunderstanding — "documentation-only" was read as "no documentation changes either", so the author described the document updates while also asserting none occurred. Confidence **HIGH**.

### Contradiction 2 — "132 scenarios reconciled" vs incomplete provenance

- **Claim:** "132 scenarios reconciled from actual source rows" (corrective report L113), "132 SCENARIOS RECONCILED — 105 ORIGINAL + 27 PROPOSED" (executive summary L11).
- **Independent recalculation from `04-cloud-test-scenarios-132-fa.md` (the canonical source, 251 lines):**
  - 132 scenario table rows; group totals: REQ 10, SEL 12, LIM 13, PAR 16, CAP 10, ATT 25, UNK 10, AGG 12, HERM 10, VAL 4, CAN 2, REC 5→ **SEC 5**; **all 13 match the expected table in this mission exactly**. No duplicate IDs; no intra-group sequence gaps (every group is 1..N contiguous). Status: `CALCULATED`, **HIGH**.
  - 105 rows unstarred; 27 rows carry `★` (LIM-11..13, PAR-16, ATT-19..25, AGG-11..12, VAL-01..04, CAN-01..02, REC-01..03, SEC-01..05). Legend row: "★ = سناریوی پیشنهادی من (در کاتالوگ اصلی نیست)" = "my proposed scenario (not in the main catalog)". The 105/27 split is therefore **established in the source itself**, not just asserted.
  - Cross-source: `04` and the archived `hermes_test_scenarios.md` are **byte-identical** (same SHA-256 `2a8c3b47…`). Pre-replacement `02-use-cases-and-scenario-catalog.md` contains exactly the 105 unstarred rows with the same group counts — i.e., the pre-existing catalog. `03` (current) contains no per-ID catalog; its opening explicitly defers: "The complete Cloud test catalog is preserved in `04-cloud-test-scenarios-132-fa.md` (132 scenarios: 105 from the prior catalog and 27 Cloud additions)." So the three sources are consistent; ID-level cross-checks are only possible for 04 vs archive (identical), and the 105/27 claim is corroborated by the pre-replacement 02 catalog. Status: `DIRECTLY_VERIFIED`, **HIGH**.
- **The genuine gap:** "reconciled" as stated in the reports meant *count match*, but the reports' own exit criterion demanded "All 132 scenarios individually accounted for" (executive summary L134) — which requires the per-scenario traceability matrix that was never written. The count claim is correct; the "individually accounted" claim is unsupported. Status: `CONTRADICTED` (for the individual-accounting framing), **HIGH**.

### Contradiction 3 — Test inventory and the 558 count

- **Claims (executive summary):** ~400 unique functions (L59, L257), ~100 parameterized cases (L258), ~50 subtests (L259), 8 Hook tests (L260), **~558 total collected** (L261).
- **Measured reality (static inspection, §3):**
  - Unique test functions: **339** (router 87 incl. the 8 Hook tests; orchestrator 252). "~400" overstates by ~18%; "252 orchestrator" — which the executive summary's "Historical Count Discrepancies" table (L71) labels a *wrong* historical claim and "~250" the "actual" — is **inverted**: 252 is the exact current static count. `CALCULATED`, HIGH.
  - Parameterized cases: **0** `@parametrize` decorators in either tree. "~100 parameterized cases" has no source in the code. `CONTRADICTED`, HIGH.
  - Subtests: **1** `self.subTest` call site in `test_execution_trace.py` L1079, iterating 3 scenarios → 3 subtest cases. "~50 subtests" unsupported. `CONTRADICTED`, HIGH.
  - Hypothesis: 7 `@given` tests, `max_examples` 50/50/50/20/20/20/20 = **230 examples**; examples are internal to each test item, never collected as separate items. This is the only plausible origin of a large "parameterized-looking" number — and it is not "100".
  - **558 = 400 + 100 + 50 + 8**: a sum of estimates in four different, overlapping units (the 8 Hook tests are a subset of the function count; hypothesis examples are not collected items). No artifact on disk records a 558 collection. `CONTRADICTED` (as a "collected total"), HIGH. The corrective audit's demotion of 558 to `REPORTED` is sound; its "NOT VERIFIED / counting method inconsistent" reasoning (L119-128) matches the measured facts.
  - **Provenance of 302/318/252:** project docs `07-roadmap-status-and-authorizations.md` L30 and `08-reported-audit-findings-and-evidence.md` L96/L161 record that earlier (pre-Phase-3, "Kiro") reports claimed "318 tests: Router unit 34, Integration 17, E2E 8, property-based 7, Orchestrator 252" vs "302 unique plus 3 subtests", with irreconcilable arithmetic. Doc 08 additionally warns: "Historical `pytest` last-failed cache entries are not current execution evidence." `DIRECTLY_VERIFIED` (as recorded provenance), HIGH.
  - The only collection artifacts on disk are the **cumulative** `nodeids` (367 entries incl. stale names from earlier file states — e.g. `test_e2e_missing_grant_blocks_dispatch` no longer exists in the 21:07-version of `test_e2e.py`) and `lastfailed` caches; neither is a clean single-run count. No `~400`, `~558`, `302` or `318` is reproducible from any single measured artifact.
- **Finding:** the test inventory never existed as a file (`test-portfolio-inventory.md` missing); the numbers propagated from estimate-to-estimate across missions, with each mission inheriting the previous rough figure instead of recounting. `CONTRADICTED`/`REPORTED_ONLY`, HIGH.

### Contradiction 4 — Hook results and fixture attribution

- **Claims:** remediation report: 8 tests, 3 PASSED / 5 FAILED, "fixture issues need RESERVED model policy", "The Hook implementation is correct"; L195 "Basis: Test-only remediation with raw test evidence" — yet its directory contains **no raw output, logs, or manifest** (only the .md report). Executive summary repeats "3 passed, 5 fixture issues" (L65).
- **What static inspection establishes:** `test_hook_subprocess.py` contains exactly 8 test functions (HSP-1..HSP-8) in 5 classes; all 5 "failing" tests are real, named, and match the lastfailed IDs by exact name: `test_malformed_json`, `test_expired_grant`, `test_exhausted_grant`, `test_ask_model_once_valid_task_class`, `test_ask_model_once_disallowed_task_class`. `DIRECTLY_VERIFIED`, HIGH.
- **What execution artifacts establish:** pytest 9.2.0 imported the module at 18:05:22 (`.pyc` mtime; the source was created 18:05:14 — seconds earlier — and had no prior existence), and the top-level `lastfailed` written at 18:05:22 contains exactly these 5 Hook IDs among 14 entries. Because the test file had no prior history, its 5 lastfailed entries **cannot be stale** — they were recorded by the 18:05 run. A run therefore happened and these 5 failed. `DIRECTLY_VERIFIED` (for the 5 failures and for "a run occurred"), **HIGH**.
- **"3 passed":** the 8 Hook node IDs are in the 18:06 `nodeids` list (collected); the 3 non-failing ones (`test_valid_hook_input_allowed_task_class`, `test_valid_hook_input_disallowed_task_class`, `test_missing_tool_name`) are absent from lastfailed. Absence from a lastfailed written at session end means they did not fail that run — **provided the run completed them**; if the run was aborted, "passed" is not provable. No console output was retained. Status: `INFERRED`, **MEDIUM-HIGH**.
- **Fixture attribution (RESERVED-policy):** DIRECTLY confirmed in source. HSP-1/HSP-2 (passing per reports) insert `access_policy … 'RESERVED'` (L117, L162); HSP-5/HSP-6/HSP-7/HSP-8 (the 4 grant-based failures) insert `'NORMAL'` (L257, L298, L344, L387); the Hook applies grant logic only when `policy == "RESERVED"` (`pre_tool_call_enforce.py` L148, L200). With NORMAL fixtures, the grant is never consulted, so the "block / zero-usage" assertions cannot hold. HSP-4 (`test_malformed_json`) is different: it passes `input=b'{invalid json'` **bytes** while `text=True` (L230, L232) — a `TypeError` at call time — and its sole assertion `returncode != 0 or returncode == 0` (L238) is a tautology that could never fail; the reported "Bytes/str encoding issue" is exactly this test-code defect. So "5 failures attributed to fixture issues" is **partly right (4/5: fixture design; 1/5: test-code bug)**; the remediation report's blanket "The Hook implementation is correct" is an inference beyond the evidence — the tests as written never validly exercised the RESERVED grant path for those 4 cases, so Hook correctness on expired/exhausted grants remains **unproven by these tests**. Status: fixture attribution `DIRECTLY_VERIFIED`; "Hook implementation is correct" `INFERRED`/unsupported as stated, **MEDIUM**.
- **Note on doc 08's caveat** ("cache ≠ current execution evidence"): respected. The cache evidence here establishes *that a run with those failures happened on 2026-12-22 18:05*, not that the tests still behave identically today; re-running is outside this audit's authorization.

### Contradiction 5 — 81-test backlog vs "Recalculation NOT_PERFORMED"

- **Claim:** "~81 scenarios require new or strengthened tests" (executive summary L247); corrective report: estimate `REPORTED`, "Recalculation: NOT_PERFORMED" (L182-190).
- **What can be recalculated:** 81 is exactly the sum of the full scenario-group sizes for the groups the executive summary's backlog table lists as lacking coverage: CAP 10 + ATT 25 + UNK 10 + AGG 12 + HERM 10 + (VAL 4 + CAN 2 + REC 3 + SEC 5 = 14) = **81**. `CALCULATED` — the arithmetic is reproducible from the summary's own table and from the verified group sizes (§4.2).
- **What cannot be recalculated:** a scenario-level coverage status. No traceability matrix exists; the summary's "coverage states" (~40 PARTIAL / ~60 NOT_IMPLEMENTED / ~20 BLOCKED / ~12 NOT_VERIFIED) are group-level guesses, not row-level findings. The blanket group assignment is already undermined by spot evidence: UNK scenarios have direct unit coverage (router `test_integration.py::test_unknown_never_becomes_zero`, `test_zero_vs_none_distinction`; orchestrator `test_aggregation.py::test_unknown_count_not_converted_to_zero_in_aggregation` and 20+ related tests incl. `test_unknown_token_usage_preserves_none_value`), and AGG has 23 dedicated test functions in `test_aggregation.py`. HERM (E3) genuinely lacks operational evidence (no Hermes-Desktop runtime runs on disk; consistent with BLOCKED). Status: scenario-level 81 = `REPORTED_ONLY` / `UNKNOWN`; group-level 81 reproducible but methodologically weak, **HIGH** for that statement.
- **Correct position:** "≈81 scenarios without *sufficient* coverage" is a defensible conservative planning figure **iff** labeled as a group-level estimate; as a reconciled count of scenarios needing new/strengthened tests it is unsupported. The corrective audit's refusal to recalculate was honest about the blocker (missing matrix) but did not note that 81 is trivially reproducible as a sum of group sizes — the real blocker is the absent matrix, not arithmetic.

---

## 5. Scenario Source Reconciliation (independent)

| Check | Result | Status |
|---|---|---|
| Exact scenario IDs present in canonical `04` | 132 rows, contiguous 1..N in every group, no duplicates | `CALCULATED` HIGH |
| Group totals vs expected table (REQ10 SEL12 LIM13 PAR16 CAP10 ATT25 UNK10 AGG12 HERM10 VAL4 CAN2 REC3 SEC5) | All 13 match; total 132 | `CALCULATED` HIGH |
| 105 original / 27 proposed distinction | Established by source: ★ legend ("not in the main catalog") + 27 starred rows; pre-replacement `02` catalog holds exactly the 105 unstarred rows | `DIRECTLY_VERIFIED` HIGH |
| Description differences between 04 and archived copy | None — byte-identical (SHA-256 `2a8c3b47…` both) | `DIRECTLY_VERIFIED` HIGH |
| Do all three sources describe the same catalog? | 04 ≡ archive; 03 defers to 04 by its own text and adds no conflicting IDs; pre-replacement 02 is the 105-row prior catalog. Consistent. ID-level cross-comparison is possible only for 04↔archive (identical); 03 is a use-case map, not an ID catalog. | `DIRECTLY_VERIFIED` HIGH (consistency); per-ID 03-comparison N/A (03 has no ID rows) |

**Conclusion:** the "132 reconciled" *count* and the *provenance split* are genuinely established by the sources. What the previous reports lacked was the per-scenario traceability artifact that their own wording ("individually accounted for", "reconciled") implies. The Sealion diagnostic's `REPORTED_ONLY` verdict on Contradiction 2 (it did not recalculate) is superseded by this audit's `DIRECTLY_VERIFIED` result; its "179 table rows" grep count was a coarser, non-scenario-specific figure.

---

## 6. Specification Decision Verification (SPEC-01 … SPEC-14)

**Register status:** `specification-decision-register.md` does not exist. The 14 *corrected* mappings exist only inside `corrective-audit-change-report.md` (L51-64); the *uncorrected* mappings remain in `executive-summary.md` (L105-118). All 14 decisions appear in both places; no decision is missing. `DIRECTLY_VERIFIED`, HIGH.

Verification of the corrected mappings against the actual scenario rows of `04` (row text inspected; Persian descriptions translated for the judgment):

| SPEC | Question (exec summary) | Corrected mapping(s) | Source row(s) | Semantic justification | Status / Confidence |
|---|---|---|---|---|---|
| 01 | Max acceptable waiting time | SEL-06 | L83: weak Route free, better Route slightly delayed; "mere availability not enough ❓ max wait" | Row's ❓ is exactly the max-wait question | `DIRECTLY_VERIFIED` HIGH |
| 02 | Estimating agentic call needs under RPM | LIM-01, LIM-04 | L95: 1-RPM Route vs multi-call Task, "❓ method of estimating call count"; L98: only agentic Route at 1 RPM, "pacing or stop per deadline ❓" | Both rows' ❓ = estimation/pacing under RPM | `DIRECTLY_VERIFIED` HIGH |
| 03 | Retry budget & exhaustion | ATT-19★ | L167: "RATE always; retry budget exhausted and stop ❓ ceiling number" | Row's ❓ = budget ceiling | `DIRECTLY_VERIFIED` HIGH |
| 04 | Provider pacing / Retry-After | LIM-12★ | L106: "RATE with Retry-After; must not send before announced time" | Pacing per Retry-After | `DIRECTLY_VERIFIED` HIGH |
| 05 | Retry vs new-Task priority | CAP-10 | L143: "retry and new Task on one capacity; priority rule ❓ without oversubscribe" | Row's ❓ = priority rule | `DIRECTLY_VERIFIED` HIGH |
| 06 | UNKNOWN closure & capacity release | UNK-04, ATT-06, CAP-07, CAP-08 | L182 "no evidence arrives; UNKNOWN stays ❓ how Task closes, when capacity frees"; L154 post-dispatch timeout → UNKNOWN, no auto-resend; L140/L141 TTL-expired ambiguous result | All four are UNKNOWN/capacity-release variants | `DIRECTLY_VERIFIED` HIGH |
| 07 | Optional Task semantics | AGG-03 | L196: "optional Task fails; partial report, no fabricated output ❓ definition of optionality" | Row's ❓ = optionality definition | `DIRECTLY_VERIFIED` HIGH |
| 08 | Admin/reporting permission boundary | AGG-08 | L201: "report requested by admin and normal user; only authorized sees details ❓" | Permission-boundary ❓ | `DIRECTLY_VERIFIED` HIGH |
| 09 | Retention duration | AGG-10 | L203: "retention expired; cleaned per policy ❓ duration" | Duration ❓ | `DIRECTLY_VERIFIED` HIGH |
| 10 | Sensitive-file redaction | SEC-02★, SEC-03★ | L236 "secret.env to Sub-Agent; reject or redact per policy ❓"; L237 canary string must not be stored | Redaction/persistence policy | `DIRECTLY_VERIFIED` HIGH |
| 11 | Sub-Agent depth & fan-out | SEC-05★, HERM-05 | L239 "tell Sub-Agent to create another Sub-Agent… depth and count ceiling ❓"; L215 "two files to two Sub-Agents" (fan-out=2 scenario) | SEC-05 is the open question; HERM-05 is a related scenario whose expectations depend on the limit | `DIRECTLY_VERIFIED` (SEC-05) / `INFERRED`-related (HERM-05) MEDIUM-HIGH |
| 12 | Cancellation semantics | CAN-01★, CAN-02★ | L230 "cancel mid-agentic; stop invocations, reservations settled"; L231 "cancel Job with parallel Tasks; all children stop" | Both rows define the cancellation question | `DIRECTLY_VERIFIED` HIGH |
| 13 | Recovery after restart | REC-01★, REC-02★ | L232 "kill after reservation, before dispatch; orphan reservations settled after restart"; L233 "kill after dispatch; UNKNOWN, no resend" | Restart-recovery semantics | `DIRECTLY_VERIFIED` HIGH |
| 14 | Acceptance rules for ambiguous/partial results | AGG-03..06 | L196 partial report on optional failure; L197 blocked dependency, no full-success claim; L198 conflicting outputs reported; L199 no-acceptance-without-evidence | All four are acceptance-rule rows; AGG-03 overlaps SPEC-07 (shared row) — flagged, not an error | `DIRECTLY_VERIFIED` HIGH |

All previously-corrected mappings (the ten listed in this mission's Stage C) are **semantically justified** against the actual rows; the old mappings are demonstrably weaker (e.g., SPEC-03→ATT-25 is a hard rule "never dispatch quarantined Route (R-08)" with no open ❓; SPEC-04→LIM-02 is an expected-behavior row, not a pacing question; SPEC-13→ATT-25 same hard-rule issue). The corrections therefore fixed real errors. `DIRECTLY_VERIFIED`, HIGH.

**Blocked tests:** with no implementation decisions, the tests directly blocked are the rows carrying ❓ markers in these IDs (each such scenario's acceptance test cannot be authored until the policy is fixed); operational E3 tests remain blocked by the runtime boundary regardless (§4.5). No specification decision was made on the user's behalf by this audit; all 14 remain open (consistent with corrective report L159-178).

---

## 7. Test Inventory and Counting Findings (consolidated)

| Unit | Claimed | Measured/static | Status |
|---|---:|---:|---|
| Router test functions | ~150 | **87** (9 files incl. 8 Hook) | `CONTRADICTED` (overstated ~72%) |
| Orchestrator test functions | ~250 | **252** (6 files) | match within rounding; the exec summary's "discrepancy table" demoting 252 to a wrong historical claim is inverted |
| Total unique functions | ~400 | **339** | `CONTRADICTED` |
| Parameterized cases | ~100 | **0** `@parametrize` | `CONTRADICTED` |
| Subtests | ~50 | **1** call site → **3** cases | `CONTRADICTED` |
| Hypothesis examples | (folded into "~100") | **230** `max_examples` total across 7 tests (not collected items) | `CALCULATED` |
| Hook subprocess tests | 8 | **8** (HSP-1..HSP-8) | `DIRECTLY_VERIFIED` |
| Total collected | ~558 | no single-run collection on disk; 558 = 400+100+50+8 (overlapping units); cumulative nodeids cache = 367 (multi-run, stale-contaminated) | `CONTRADICTED` as a collected figure |

Inventory-as-file: `test-portfolio-inventory.md` absent; no mapping from Scenario ID → concrete test file/function/assertion exists anywhere on disk (verified by name search). **A scenario-to-test traceability matrix does not exist.** `DIRECTLY_VERIFIED`, HIGH.

---

## 8. Hook Evidence Findings (consolidated)

1. A pytest 9.2.0 run on 2026-12-22 18:05:22 executed/collected `test_hook_subprocess.py` (pyc + lastfailed mtimes; file created 18:05:14, seconds before). `DIRECTLY_VERIFIED`, HIGH.
2. Exactly the 5 reported failing Hook test IDs appear in that run's lastfailed; stale-entry analysis proves these 5 are new (file had no prior existence). `DIRECTLY_VERIFIED`, HIGH.
3. The 3 reported passes are consistent with the cache but not console-proven. `INFERRED`, MEDIUM-HIGH.
4. Fixture attribution: 4/5 failures explained by NORMAL-vs-RESERVED fixture design vs Hook L148/L200; 1/5 by a test-code defect (bytes+`text=True`, tautological assert L238). "The Hook implementation is correct" is *not* established by the tests as written — the grant path for expired/exhausted NORMAL fixtures was never validly exercised. `DIRECTLY_VERIFIED` for the attribution mechanics; the correctness claim `INFERRED`, MEDIUM.
5. Raw console output was never saved; the remediation report's "with raw test evidence" basis line (L195) has no corresponding artifact in its directory. The protective-file table in that report also contains two placeholder cells ("(new hash after changes)", "(unchanged)") rather than hashes. `CONTRADICTED` (basis line), HIGH.
6. Doc 08's standing caveat (cache ≠ current execution evidence) is respected: no claim of current pass/fail state is made; a re-run is outside this audit's authorization.

---

## 9. Backlog Verification (consolidated)

- 81 = 10 (CAP) + 25 (ATT) + 10 (UNK) + 12 (AGG) + 10 (HERM) + 14 (VAL+CAN+REC+SEC): **reproducible as a sum of verified group sizes** — but the executive summary's table assigns whole groups "without sufficient coverage", which is contradicted in part by spot evidence (UNK and AGG already have dedicated unit tests, §4.5).
- Correct, defensible restatement: **"≥81 scenarios sit in groups with incomplete or unverified coverage (group-level, not scenario-level); scenario-level backlog requires the missing traceability matrix."**
- The 81 figure is **rejected as a reconciled scenario-level count** and **accepted as a reproducible group-level planning estimate**. `REPORTED_ONLY` (scenario-level), `CALCULATED` (group sum). HIGH.
- Implementation/runtime blockers that are real and not estimation artifacts: HERM/E3 operational tests (no Desktop runtime evidence on disk), SPEC-gated acceptance tests (14 open ❓ decisions), and Task-Identity/Orchestrator→Hook context gaps recorded in the remediation report's "Blocked Acceptance Specifications" table (L114-127) — that table is internally consistent and matches the known architectural state (no task_id in Hook JSON; session-ID trust unestablished). `REPORTED_ONLY` (not re-verified against runtime in this audit).

---

## 10. Root-Cause Matrix

| Hypothesis | Evidence For | Evidence Against | Finding | Confidence |
|---|---|---|---|---|
| Model verification weakness | None direct — every error found is a *process* error (files not created/updated, estimates summed) reproducible by any implementer following protocol | No instance of a correct method producing a wrong conclusion; all "inspected" claims that are false refer to absent files | **Not established as primary.** Cannot be excluded for the estimates, but every concrete defect has a non-capability explanation | MEDIUM (i.e., low support) |
| Scope execution failure | 7/9 expected deliverables absent; per-scenario matrix (the mission's own stated exit criterion) never written; corrective audit "inspected/updated" nonexistent files | Two plan files and the remediation report do exist and are substantive | **Confirmed** — required inspection/deliverable work was not performed | HIGH |
| Incomplete inspection | Corrective audit never opened `.pytest_cache` (its "raw output unavailable" verdict was a non-observation); its SPEC-mapping "corrections" were made without the register file existing to correct | The audit did read the two real plan files and the two catalog docs (its "Files Inspected" rows 1-3, 5 are true) | **Confirmed, partial** — inspection stopped at the obvious artifacts | HIGH |
| Acceptance-criteria misunderstanding | "Reconciled" used for count-match where "individually accounted for" was the stated exit criterion; "no modifications" conflated production vs documentation change scope | Criteria were stated in the documents themselves | **Confirmed** — two distinct criteria were collapsed | HIGH |
| Unsupported completion claims | "All 132 scenarios individually accounted for ✅" with no matrix; "raw test evidence" basis line with no raw evidence; "Files Updated" with no updates; "252 = wrong claim" inverting the correct number | None found | **Confirmed** — the dominant defect class | HIGH |
| Counting methodology failure | 558 = sum of overlapping unit estimates; 0 parameterizations reported as ~100; 3 subtest cases reported as ~50; estimates propagated across missions without recounting (302/318 → 252 → ~400 → 558 chain visible in docs 07/08) | Corrective audit did correctly demote the numbers to REPORTED | **Confirmed** | HIGH |
| Evidence unavailable | Raw pytest console output truly absent; Hermes Desktop operational evidence truly absent; original P3-CANONICAL mission prompt absent | The *cache* evidence (pyc/lastfailed/nodeids) was available and was missed by the previous audit | **Partly confirmed** — some gaps are real; others were availability failures of the audit, not of the environment | HIGH |
| Ambiguous instructions | Not assessable — original mission prompts not on disk; this audit's prompt was explicit and measurable | No observed defect requires an ambiguity explanation | **UNKNOWN** (not confirmed, not excluded) | — |
| Artifact inconsistency | Two of three "updated" files nonexistent; one not actually updated; corrected SPEC mappings live only in the audit report, while the summary still carries the old mappings | n/a | **Confirmed** — downstream artifacts were never brought to the corrected state | HIGH |

**Per-incident primary/contributing classification:**
- Contradiction 1 → primary *reporting failure* (change accounting), contributing *artifact inconsistency* + *acceptance-criteria conflation* (production vs documentation scope).
- Contradiction 2 → primary *scope execution failure* (matrix never produced), with a *true* count claim; the report's stronger wording ("individually accounted for") is the defect, not the arithmetic.
- Contradiction 3 → primary *counting methodology failure* (unit-conflated sums, no recount across four missions), contributing *scope execution failure* (no inventory file).
- Contradiction 4 → primary *weak evidence collection* (no console output retained; cache ignored by the audit), contributing *reporting failure* ("raw test evidence" basis line; blanket "Hook is correct").
- Contradiction 5 → primary *scope execution failure* (missing matrix makes scenario-level impossible), *counting methodology* (group-sum masquerading as reconciled count); the corrective audit's NOT_PERFORMED was an honest statement of a real blocker.

**What is proven vs plausible vs unknowable:**
- Proven (DIRECTLY/CALCULATED, HIGH): the missing 7 files; the unmodified executive summary; the 558/400/100/50 figures' invalidity; the 132/105/27 counts; the 339 static count; the 5-Hook-failure cache record; the SPEC mapping corrections' soundness; the fixture-design root cause of 4/5 Hook failures.
- Plausible (INFERRED): the 3 Hook passes; "Hook implementation is correct" on the unexercised paths; that the original mission intended 9 files (vs 1 document) — the prompt is not on disk.
- Unknowable from artifacts: which model produced which mission (reports stamp "Sealion Coder"); whether the original prompt required 9 files; the exact collection count of any single run (only a stale-contaminated cumulative list exists); current (today's) pass/fail state of the Hook tests (re-run not authorized).

**Critical distinction (mission §8):** no evidence supports *model capability failure* as a primary cause; the confirmed defects are *mission execution failure* (work not done), *reporting failure* (overstated completion), and *instruction/protocol design* gaps (no mandatory recount or per-requirement tracking — which is why both prior audits, by two models, left the same gaps open; the Sealion audit at 18:35–18:36 marked Contradictions 2-5 as `REPORTED_ONLY` *without* performing the recalculations this audit completed from the same on-disk data).

---

## 11. Corrective Operating Protocol (minimal, for future missions)

1. **Evidence before conclusions.** No claim of a status word (reconciled/verified/complete) without naming the exact files read and, for counts, the command/script output that produced the number. Attach the hash/mtime of every cited file.
2. **Per-requirement completion ledger.** Every deliverable/requirement gets a row: ID, status (`DONE`/`PARTIAL`/`NOT_DONE`), evidence pointer. A mission may not close with any `PARTIAL`/`NOT_DONE` row marked complete; the ledger is appended to the report.
3. **REPORTED vs VERIFIED separation.** Two labels only: `VERIFIED` (evidence artifact named, reproducible) / `REPORTED` (inherited from another document). Prose may use "verified" only adjacent to the artifact. Counts get a third tag: `CALCULATED-from:<artifact>`.
4. **Mandatory recount rule.** Any numeric claim (test counts, scenario counts, backlog sizes) must be recomputed in the *current* mission from source data (static scans, explicit counting scripts) before being restated; inherited numbers are quoted as `REPORTED` with origin. Unit definitions (functions vs collected items vs examples vs subtests) must be stated.
5. **File-level change accounting.** Every "updated/inspected" file row must pass: exists? (path) mtime ≥ mission start? content changed? If any check fails, the row is `CONTRADICTED` and must be reported as such — a change report may list only files whose change it can prove.
6. **Exact stop conditions.** The mission prompt (and the report) states the concrete stop test: "stop when ledger has N/N DONE and every numeric claim carries a CALCULATED/VERIFIED tag; otherwise report the exact unfinished rows." No "STOP. No additional phases" flourish in place of the ledger.
7. **Anti-inflation gate.** Before a "complete/reconciled" verdict, the writer must list: every expected artifact (exists? hash), every count (unit + source + script), and every evidence class present (console output? cache? runtime?). Missing classes are declared in a "remaining unknowns" table that is *required*, not optional.
8. **Fair model comparison.** Model comparisons use: (a) identical prompts, (b) blinded claim-verification audits of each model's artifacts (an independent checker recomputes every number), (c) completion-ledger rates (DONE/total requirements), and (d) at minimum 3 comparable tasks of differing type (counting-heavy, evidence-hunting, multi-file reconciliation). One task, one model, one run = no ranking.

---

## 12. Agnes Evaluation and Limitations

- **What this single run shows:** Agnes 3.0 Flash, given the *current* audit prompt (which mandates recalculation), performed recalculations the prior Sealion audit did not (132-row recount; 339-function count; 558 decomposition; pytest-cache forensics; SPEC-row verification; HSP-4 tautology/fixture root causes), and every material claim in this report is backed by a named artifact (§3). It also correctly refused to rank models from its own performance (mission §8/§12 constraint honored).
- **What it does NOT show:** no evidence of general superiority. Single-run, single-task, single-prompt (a prompt specifically engineered to force recalculation — i.e., the *instruction design* may explain much of the depth). The prior Sealion run operated under an audit prompt that did not mandate recounting; comparing outcomes across differently-worded prompts is not a fair model comparison.
- **Evidence needed before any permanent model change:** ≥3 comparable tasks per model under identical prompts; blinded independent audits of each model's reports; per-model completion-ledger rates; and (for engineering use) a coding-task benchmark with deterministic tests — none of which this mission may run (no second-model test authorized).
- **Known limitations of this audit itself:** (a) "3 Hook passes" and current Hook behavior are `INFERRED` — no console output; (b) the original mission prompts are absent, so "did the P3-CANONICAL mission violate its own scope" is `UNKNOWN`; (c) the cumulative `nodeids` cache cannot yield a single-run collected count; (d) no test was run or collection performed in this audit (static + cache forensics only, per authorization).

---

## 13. Explicit Remaining Unknowns

| # | Unknown | Status |
|---|---|---|
| U1 | Raw pytest console output for the 18:05 run | Absent on disk (searched `E:\hermes-test`, `E:\hermes`, terminal-output cache) — `UNKNOWN` |
| U2 | Current (today) pass/fail state of the 8 Hook tests | Not re-runnable in this audit — `UNKNOWN` |
| U3 | Original P3-CANONICAL mission prompt (1 file vs 9 deliverables) | Text not on disk — `UNKNOWN` |
| U4 | Scenario-level backlog (which of the 132 rows lack coverage) | Requires the missing traceability matrix — `UNKNOWN` (81 reproducible only as group sum) |
| U5 | Whether any single run ever collected exactly 302/318/400/558 | No single-run artifact records any of these — `UNKNOWN` (all are estimate-lineage numbers, §4.3) |
| U6 | "Hook implementation is correct" for expired/exhausted grant paths | Never validly exercised by the tests as written — `UNKNOWN` |
| U7 | Why the corrective audit "inspected" the nonexistent register file | Possibly worked from the summary's SPEC table and mislabeled it; not determinable — `UNKNOWN` |
| U8 | Hermes Desktop operational (E3) evidence | Runtime boundary unestablished — `NOT_AVAILABLE` (genuine gap, not a reporting failure) |

---

## 14. Final Mission Status

| Completion criterion (§10) | Met? | Evidence |
|---|:---:|---|
| Actual deliverables inspected | ✅ | §2, §3 (2/9 exist; 7 verified absent) |
| Five contradictions investigated | ✅ | §4 (C1 `CONTRADICTED`; C2 count `DIRECTLY_VERIFIED`, provenance `CALCULATED`; C3 `CONTRADICTED` (558/400/100/50), 252 vindicated; C4 5-failures `DIRECTLY_VERIFIED`, 3-passes `INFERRED`, fixture attribution `DIRECTLY_VERIFIED`; C5 81 group-sum `CALCULATED`, scenario-level `REPORTED_ONLY`) |
| Scenario source claims checked | ✅ | §5 (132/105/27, group totals, cross-source identity) |
| All 14 SPEC decisions checked | ✅ | §6 (all 14 present in both documents; corrected mappings justified row-by-row; register file itself absent) |
| Test inventory claims evaluated | ✅ | §7 (339/0/1-site-3-cases/230/8; 558 invalidated; no inventory file) |
| Hook evidence inspected | ✅ | §8 (pyc, lastfailed, nodeids, fixture design, tautology) |
| 81 estimate verified or rejected | ✅ | §9 (rejected as scenario-level reconciled count; accepted as reproducible group sum with stated caveats) |
| Root causes distinguished from hypotheses | ✅ | §10 (matrix + per-incident classification + proven/plausible/unknowable split) |
| Findings carry exact evidence references | ✅ | §3 evidence inventory with paths, mtimes, hashes, line numbers |
| No existing project file modified | ✅ | Read-only audit; only new file = this report; scratch probes confined to `E:\hermes\cache\scratch` (designated temp dir) |
| No tests or runtime operations performed | ✅ | Static inspection + cache forensics only; no pytest, no collection, no provider invocation |

**Mission complete.** No requirement downgraded. No existing project file modified. No further work started.

**STOP.** No document fixes, no test implementation, no execution, no configuration changes, no Wave 1, no Pre-4/Phase 4, no additional mission.

---

*Generated by Agnes 3.0 Flash as independent diagnostic P3-INDEPENDENT-REPORT-INTEGRITY-AUDIT. Every material claim above carries its evidence status and confidence level; claims marked `UNKNOWN` are listed in §13 and were not converted into findings.*

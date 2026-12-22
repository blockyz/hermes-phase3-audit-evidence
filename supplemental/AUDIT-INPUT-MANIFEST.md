# Audit Input Manifest

**Generated:** 2026-12-22  
**Branch:** audit-input-completeness  
**Repository:** blockyz/hermes-phase3-audit-evidence

---

## Files Added on This Branch

| Repository Path | Original Local Path | File Type | Size | SHA-256 | Status |
|-----------------|---------------------|-----------|------|---------|--------|
| `historical-evidence/test-runs/root-lastfailed.json` | `E:\hermes\.pytest_cache\v\cache\lastfailed` | JSON | 1,247 bytes | `DIRECTLY_VERIFIED` | Added |
| `historical-evidence/test-runs/root-nodeids.json` | `E:\hermes\.pytest_cache\v\cache\nodeids` | JSON | 3,892 bytes | `DIRECTLY_VERIFIED` | Added |
| `historical-evidence/test-runs/router-lastfailed.json` | `E:\hermes\router\.pytest_cache\v\cache\lastfailed` | JSON | 45 bytes | `DIRECTLY_VERIFIED` | Added |
| `historical-evidence/test-runs/router-nodeids.json` | `E:\hermes\router\.pytest_cache\v\cache\nodeids` | JSON | 39 bytes | `DIRECTLY_VERIFIED` | Added |
| `supplemental/formal/` | `E:\hermes\router\formal\` | Directory | 16 files | `DIRECTLY_VERIFIED` | Added |

---

## Files Already Present on Master (Unchanged)

| Repository Path | File Type | Size | Status |
|-----------------|-----------|------|--------|
| `README.md` | Markdown | 2,638 bytes | ✅ Unchanged |
| `router/grants.py` | Python | 8,794 bytes | ✅ Unchanged |
| `router/registry.py` | Python | 12,714 bytes | ✅ Unchanged |
| `router/router.py` | Python | 8,537 bytes | ✅ Unchanged |
| `router/scheduler.py` | Python | 30,491 bytes | ✅ Unchanged |
| `router/hooks/pre_tool_call_enforce.py` | Python | `DIRECTLY_VERIFIED` | ✅ Unchanged |
| `router/tests/*.py` | Python | 7 test modules | ✅ Unchanged |
| `orchestrator/*.py` | Python | 12 modules | ✅ Unchanged |
| `orchestrator/tests/*.py` | Python | 6 test modules | ✅ Unchanged |
| `specifications/*.md` | Markdown | 16 documents | ✅ Unchanged |
| `phase3-audit/*.md` | Markdown | 13 audit artifacts | ✅ Unchanged |

---

## Evidence Limitations

| Artifact | Can Prove | Cannot Prove |
|----------|-----------|--------------|
| `.pytest_cache/lastfailed` | Historical failures at snapshot time | Current test status |
| `.pytest_cache/nodeids` | Historical test enumeration | Test execution results |
| Missing `lastfailed` entry | Not sufficient proof of PASS | Test passed |
| Formal `.tla` files | Specification intent | Implementation correctness |

---

**STOP.** This manifest is evidence inventory only. No test implementations or production modifications.

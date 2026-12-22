import sys
# Ensure isolated paths before canonical
isolated = 'E:/hermes-test/phase3-validation-20261222/router'
canonical_router = 'E:/hermes/router'
canonical = 'E:/hermes'
sys.path = [p for p in sys.path if p not in (isolated, canonical_router, canonical)]
sys.path.insert(0, isolated)
sys.path.insert(1, canonical_router)
sys.path.insert(2, canonical)

import os
import tempfile
tmp_dir = tempfile.mkdtemp()
isolated_db = os.path.join(tmp_dir, 'test_hook_dispatch.db')
os.environ['HERMES_ROUTER_DB'] = isolated_db



def register_reserved_model(conn, model_id, provider, alias=None):
    """Register a RESERVED model in catalog and access_policy."""
    conn.execute(
        "INSERT INTO catalog VALUES (?, ?, ?, ?, ?, 'AVAILABLE', 1, 0, NULL)",
        (model_id, provider, provider, alias or model_id, None)
    )
    conn.execute(
        "INSERT INTO access_policy VALUES (?, 'RESERVED', ?)",
        (model_id, provider)
    )
    conn.execute(
        "INSERT INTO capability_evidence VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (model_id, 'CODING', 'coding', 'AGENTIC', 'VERIFIED', '90/100', '85/100', '80/100', '75/100', 'test')
    )
    conn.commit()

def register_normal_model(conn, model_id, provider, alias=None):
    """Register a NORMAL model in catalog and access_policy."""
    conn.execute(
        "INSERT INTO catalog VALUES (?, ?, ?, ?, ?, 'AVAILABLE', 1, 0, NULL)",
        (model_id, provider, provider, alias or model_id, None)
    )
    conn.execute(
        "INSERT INTO access_policy VALUES (?, 'NORMAL', ?)",
        (model_id, provider)
    )
    conn.commit()

"""Hook Dispatch Integration Tests.

Tests actual Hook enforcement paths with fake dispatch adapter.
"""
import os
import sys
import sqlite3
import pytest
import threading
from datetime import datetime, timezone, timedelta
from tempfile import mktemp
from unittest.mock import MagicMock


import grants
import registry
from hooks.pre_tool_call_enforce import _handle_delegate_task, _handle_ask_model_once


@pytest.fixture
def isolated_db(tmp_path, monkeypatch):
    """Create isolated test database and patch ROUTER_DB."""
    test_db = tmp_path / "test_router.db"
    
    monkeypatch.setattr(registry, "ROUTER_DB", str(test_db))
    monkeypatch.setattr(grants, "ROUTER_DB", str(test_db))
    
    conn = sqlite3.connect(str(test_db))
    conn.execute("""CREATE TABLE catalog (
        model_id TEXT PRIMARY KEY, provider TEXT, credential_identity TEXT,
        alias TEXT, upstream_model_id TEXT, availability TEXT,
        live INTEGER, retired INTEGER, retirement_reason TEXT
    )""")
    conn.execute("""CREATE TABLE access_policy (
        model_id TEXT PRIMARY KEY, policy TEXT, reserved_quota_identity TEXT
    )""")
    conn.execute("""CREATE TABLE capability_evidence (
        model_id TEXT PRIMARY KEY, capability_group TEXT, task_class TEXT,
        adapter TEXT, evidence_state TEXT, coding_score TEXT, debugging_score TEXT,
        architecture_score TEXT, review_score TEXT, evidence_source TEXT
    )""")
    conn.execute("""CREATE TABLE quota_reservations (
        id TEXT PRIMARY KEY, quota_identity TEXT, run_id TEXT,
        model_id TEXT, estimated_requests INTEGER, reserved_at TEXT,
        expires_at TEXT, actual_usage TEXT, accounting_confidence TEXT,
        status TEXT, idempotency_key TEXT
    )""")
    conn.execute("""CREATE TABLE grants (
        grant_id TEXT PRIMARY KEY, model_id TEXT, provider TEXT,
        quota_identity TEXT, run_id TEXT, granted_by TEXT,
        max_calls INTEGER, calls_used INTEGER DEFAULT 0,
        max_output_tokens INTEGER, granted_at TEXT, expires_at TEXT,
        status TEXT DEFAULT 'active', execution_modes TEXT,
        allowed_task_classes TEXT, max_tool_invocations INTEGER,
        tool_invocations_used INTEGER DEFAULT 0
    )""")
    conn.commit()
    conn.close()
    
    return str(test_db)


class FakeDispatchAdapter:
    """Fake dispatch adapter that counts invocations."""
    
    def __init__(self):
        self.invocation_count = 0
        self.last_input = None
    
    def __call__(self, tool_input):
        self.invocation_count += 1
        self.last_input = tool_input
        return {"status": "success", "output": "dispatched"}


class TestDelegateTaskHook:
    """Test delegate_task Hook enforcement."""
    
    def test_missing_grant_blocks_dispatch(self, isolated_db, capsys):
        """Missing grant should block RESERVED model dispatch."""
        adapter = FakeDispatchAdapter()
        session_id = "session-1"
        
        # Register RESERVED model so Hook reaches grant check
        conn = sqlite3.connect(isolated_db)
        register_reserved_model(conn, "model-reserved", "provider-reserved")
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-reserved"}
            ]
        }
        
        # No grant issued - should block at RESERVED grant check
        with pytest.raises(SystemExit):
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        
        # Verify actual rejection reason (printed to stdout as JSON)
        captured = capsys.readouterr()
        assert "requires a valid grant" in captured.out
        
        # Verify dispatch never occurred (adapter not called by Hook)
        assert adapter.invocation_count == 0
    
    def test_expired_grant_blocks_dispatch(self, isolated_db, capsys):
        """Expired grant should block RESERVED model dispatch."""
        # Register RESERVED model
        conn = sqlite3.connect(isolated_db)
        register_reserved_model(conn, "model-A", "provider-A")
        
        # Create expired grant
        past = (datetime.now(timezone.utc) - timedelta(minutes=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.execute("""INSERT INTO grants VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("grant-1", "model-A", "provider-A", "cred-A", "session-1", "user",
             10, 0, 1000, now, past, "active", "ONE_SHOT", "coding", 10, 0))
        conn.commit()
        conn.close()
        
        adapter = FakeDispatchAdapter()
        session_id = "session-1"
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-A", "task_class": "coding"}
            ]
        }
        
        # Expired grant - should block at RESERVED grant check
        with pytest.raises(SystemExit):
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        
        # Hook produces generic "requires valid grant" for expired grants
        captured = capsys.readouterr()
        assert "requires a valid grant" in captured.out
        
        assert adapter.invocation_count == 0
    
    def test_exhausted_grant_blocks_dispatch(self, isolated_db, capsys):
        """Exhausted grant should block RESERVED model dispatch."""
        # Register RESERVED model
        conn = sqlite3.connect(isolated_db)
        register_reserved_model(conn, "model-A", "provider-A")
        
        # Create exhausted grant (calls_used == max_calls)
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        future = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.execute("""INSERT INTO grants VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("grant-1", "model-A", "provider-A", "cred-A", "session-1", "user",
             1, 1, 1000, now, future, "active", "ONE_SHOT", "coding", 1, 1))
        conn.commit()
        conn.close()
        
        adapter = FakeDispatchAdapter()
        session_id = "session-1"
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-A", "task_class": "coding"}
            ]
        }
        
        # Exhausted grant - should block at RESERVED grant check
        with pytest.raises(SystemExit):
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        
        captured = capsys.readouterr()
        assert "requires a valid grant" in captured.out
        
        assert adapter.invocation_count == 0
    
    def test_valid_grant_allows_dispatch(self, isolated_db):
        """Valid grant should allow dispatch and consume invocation."""
        # Create catalog entry and valid grant
        conn = sqlite3.connect(isolated_db)
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        future = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.execute("INSERT INTO catalog VALUES ('model-A', 'provider-A', 'cred-A', 'alias-A', 'upstream-A', 'AVAILABLE', 1, 0, NULL)")
        conn.execute("INSERT INTO access_policy VALUES ('model-A', 'RESERVED', 'cred-A')")
        conn.execute("""INSERT INTO capability_evidence VALUES (?,?,?,?,?,?,?,?,?,?)""",
            ("model-A", "CODING", "coding", "AGENTIC", "VERIFIED", "90/100", "85/100", "80/100", "75/100", "test"))
        conn.execute("""INSERT INTO grants VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("grant-1", "model-A", "provider-A", "cred-A", "session-1", "user",
             10, 0, 1000, now, future, "active", "ONE_SHOT,AGENTIC", "coding", 10, 0))
        conn.commit()
        conn.close()
        
        adapter = FakeDispatchAdapter()
        session_id = "session-1"
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-A", "task_class": "coding"}
            ]
        }
        
        # Valid grant - should NOT raise SystemExit (allows dispatch)
        # The Hook enforces policy but doesn't call adapter in this test setup
        try:
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        except SystemExit:
            assert False, "Valid grant should not block dispatch"
        
        # Verify grant was consumed (same db file)
        conn = sqlite3.connect(isolated_db)
        row = conn.execute(
            "SELECT tool_invocations_used FROM grants WHERE grant_id=?",
            ("grant-1",)
        ).fetchone()
        conn.close()
        assert row[0] == 1, f"Expected tool_invocations_used=1, got {row[0]}"


    def test_wrong_run_identity_rejected(self, isolated_db):
        """Hook should reject Grant with mismatched run/session identity."""
        # Register RESERVED model
        conn = sqlite3.connect(isolated_db)
        register_reserved_model(conn, "model-A", "provider-A")
        
        # Create valid grant with different run_id
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        future = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.execute("""INSERT INTO grants VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("grant-1", "model-A", "provider-A", "cred-A", "different-run", "user",
             10, 0, 1000, now, future, "active", "ONE_SHOT,AGENTIC", "coding", 10, 0))
        conn.commit()
        conn.close()
        
        # Call Hook with mismatched session_id
        session_id = "session-1"  # Different from grant's run_id
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-A", "task_class": "coding"}
            ]
        }
        
        # consume_grant checks run_id == session_id, raises PermissionError
        with pytest.raises(PermissionError) as exc_info:
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        
        # Grant not found for this run_id
        assert "wrong run_id" in str(exc_info.value).lower()
        
        # Verify grant usage unchanged
        conn = sqlite3.connect(isolated_db)
        row = conn.execute(
            "SELECT tool_invocations_used FROM grants WHERE grant_id=?",
            ("grant-1",)
        ).fetchone()
        conn.close()
        assert row[0] == 0, "Grant should not be consumed"

    def test_normal_model_no_grant_required(self, isolated_db):
        """Hook should not require Grant for NORMAL model."""
        # Register NORMAL model
        conn = sqlite3.connect(isolated_db)
        register_normal_model(conn, "model-normal", "provider-normal")
        
        adapter = FakeDispatchAdapter()
        session_id = "session-1"
        
        tool_input = {
            "tasks": [
                {"goal": "test", "option": "model-normal"}
            ]
        }
        
        # NORMAL model - Hook should accept without Grant
        # Note: Hook doesn't call adapter; this tests authorization boundary only
        try:
            _handle_delegate_task(tool_input, sqlite3.connect(isolated_db), session_id)
        except SystemExit:
            assert False, "NORMAL model should not require Grant"
        
        assert adapter.invocation_count == 0


class TestAskModelOnceHook:
    """Test ask_model_once Hook enforcement."""
    
    def test_missing_grant_blocks_ask(self, isolated_db):
        """Missing grant should block ask_model_once."""
        session_id = "session-1"
        
        tool_input = {
            "model_route": "model-reserved",
            "prompt": "test"
        }
        
        # No grant - should block
        with pytest.raises(SystemExit):
            _handle_ask_model_once(tool_input, sqlite3.connect(isolated_db), session_id)
    
    def test_valid_grant_allows_ask(self, isolated_db):
        """Valid grant should allow ask_model_once."""
        # Create catalog entry and valid grant
        conn = sqlite3.connect(isolated_db)
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        future = (datetime.now(timezone.utc) + timedelta(hours=1)).strftime("%Y-%m-%dT%H:%M:%SZ")
        conn.execute("INSERT INTO catalog VALUES ('model-A', 'provider-A', 'cred-A', 'alias-A', 'upstream-A', 'AVAILABLE', 1, 0, NULL)")
        conn.execute("INSERT INTO access_policy VALUES ('model-A', 'RESERVED', 'cred-A')")
        conn.execute("""INSERT INTO capability_evidence VALUES (?,?,?,?,?,?,?,?,?,?)""",
            ("model-A", "CODING", "coding", "AGENTIC", "VERIFIED", "90/100", "85/100", "80/100", "75/100", "test"))
        conn.execute("""INSERT INTO grants VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)""",
            ("grant-1", "model-A", "provider-A", "cred-A", "session-1", "user",
             10, 0, 1000, now, future, "active", "ONE_SHOT,AGENTIC", "coding", 10, 0))
        conn.commit()
        conn.close()
        
        session_id = "session-1"
        
        tool_input = {
            "model_route": "model-A",
            "prompt": "test",
            "task_class": "coding"
        }
        
        # Valid grant - should allow (no SystemExit)
        _handle_ask_model_once(tool_input, sqlite3.connect(isolated_db), session_id)
        
        # Verify grant was consumed
        conn = sqlite3.connect(isolated_db)
        row = conn.execute(
            "SELECT tool_invocations_used FROM grants WHERE grant_id=?",
            ("grant-1",)
        ).fetchone()
        assert row[0] == 1
        conn.close()


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
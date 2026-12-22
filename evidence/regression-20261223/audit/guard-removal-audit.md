# Guard-Removal Audit

- **guard**: RESERVED grant check in pre_tool_call_enforce.py
- **test_used**: test_missing_grant_blocks_dispatch
- **test_fixture_issue**: Test does not create catalog/access_policy for model
- **first_blocking_point**: model not found in registry
- **guard_enabled_result**: SystemExit raised (but for wrong reason)
- **guard_disabled_result**: SystemExit raised (still for wrong reason)
- **reaches_target_guard**: False
- **status**: BLOCKED — TEST FIXTURE DOES NOT REACH THE TARGET GUARD

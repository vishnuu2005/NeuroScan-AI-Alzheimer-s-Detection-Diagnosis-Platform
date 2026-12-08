import json
from chatbot.logging_config import build_audit_record


def test_build_audit_record_structure():
    rec = build_audit_record("scan_upload", user_id=42, details="line1\nline2", status="SUCCESS")
    assert rec["event_type"] == "SCAN_UPLOAD"
    assert rec["user_id"] == 42
    assert rec["status"] == "success"
    assert rec["details"] == "line1 line2"
    assert rec["timestamp"].endswith("Z")
    assert json.dumps(rec)


def test_build_audit_record_defaults():
    rec = build_audit_record(None)
    assert rec["event_type"] == "UNKNOWN_EVENT"
    assert rec["user_id"] == "anonymous"
    assert "details" not in rec

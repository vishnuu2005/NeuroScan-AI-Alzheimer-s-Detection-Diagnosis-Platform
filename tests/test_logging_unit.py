"""
Unit tests for structured log injection sanitization in chatbot/logging_config.py.
"""
from chatbot.logging_config import sanitize_log_value, log_clinical_event


def test_sanitize_log_value_strips_newlines_and_escapes_quotes():
    raw = 'line1\n"injected": true\r\nline2'
    cleaned = sanitize_log_value(raw)
    assert "\n" not in cleaned
    assert "\r" not in cleaned
    assert '\\"injected\\"' in cleaned


def test_log_clinical_event_accepts_unsafe_details():
    log_clinical_event("SCAN_UPLOAD\nFAKE", user_id="u1\nadmin", details='bad "quote"\nline')

"""
Unit tests for scan summary and cohort aggregation helpers in chatbot/formatters.py.
"""
from datetime import datetime
from chatbot.formatters import format_scan_summary, summarize_cohort


def test_format_scan_summary():
    dt = datetime(2026, 12, 8, 12, 0)
    summary = format_scan_summary(10, "MildDemented", 84.567, created_at=dt, processing_ms=42.3)
    assert summary["id"] == 10
    assert summary["display_label"] == "Mild Dementia"
    assert summary["risk_tier"] == "mild"
    assert summary["confidence"] == 84.57
    assert summary["created_at"].startswith("2026-12-08")


def test_summarize_cohort():
    empty = summarize_cohort([])
    assert empty == {"total": 0, "avg_confidence": 0.0, "by_stage": {}}

    cohort = summarize_cohort([
        {"prediction": "NonDemented", "confidence": 90.0},
        {"prediction": "MildDemented", "confidence": 70.0},
    ])
    assert cohort["total"] == 2
    assert cohort["avg_confidence"] == 80.0
    assert cohort["by_stage"]["NonDemented"] == 1

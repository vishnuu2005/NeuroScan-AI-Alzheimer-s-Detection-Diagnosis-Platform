"""
Unit tests for CSV scan export and spreadsheet formula-injection sanitization.
"""
from chatbot.formatters import scans_to_csv


def test_scans_to_csv_escapes_formula_prefixes():
    csv_text = scans_to_csv([
        {
            "id": 1,
            "prediction": "MildDemented",
            "confidence": 82.4,
            "model_version": "=CMD|calc",
            "created_at": "2026-12-08T12:00:00",
        }
    ])
    lines = [l for l in csv_text.strip().splitlines() if l]
    assert len(lines) == 2
    assert "scan_id,prediction,display_label,risk_tier,confidence,model_version,created_at" in lines[0]
    assert "'=CMD|calc" in lines[1]
    assert "Mild Dementia" in lines[1]

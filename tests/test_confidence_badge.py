import pytest
from chatbot.formatters import format_confidence_display, get_confidence_band


def test_confidence_bands():
    assert get_confidence_band(92.4)["band"] == "high"
    assert get_confidence_band(80.0)["band"] == "high"
    assert get_confidence_band(65.0)["band"] == "moderate"
    assert get_confidence_band(50.0)["band"] == "moderate"
    assert get_confidence_band(24.9)["band"] == "low"


def test_confidence_band_handles_invalid_inputs():
    assert get_confidence_band(None)["band"] == "unknown"
    assert get_confidence_band("bad")["band"] == "unknown"
    assert get_confidence_band(float("nan"))["band"] == "unknown"


def test_format_confidence_display():
    assert format_confidence_display(87.456) == "87.5%"
    assert format_confidence_display(120.0) == "100.0%"
    assert format_confidence_display(-5.0) == "0.0%"
    assert format_confidence_display(None) == "N/A"

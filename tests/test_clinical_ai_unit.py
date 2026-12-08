"""
Unit tests for clinical disclaimer enforcement and stage metadata helpers.
"""
from chatbot.clinical_ai import ensure_clinical_disclaimer, get_supported_stages


def test_ensure_clinical_disclaimer_idempotent():
    plain = "Alzheimer's staging describes progression trends."
    with_disc = ensure_clinical_disclaimer(plain)
    assert "not a medical diagnosis" in with_disc.lower()
    assert ensure_clinical_disclaimer(with_disc) == with_disc


def test_get_supported_stages_keys():
    stages = get_supported_stages()
    for expected in ("NonDemented", "VeryMildDemented", "MildDemented", "ModerateDemented", "Uncertain"):
        assert expected in stages
        assert "title" in stages[expected]

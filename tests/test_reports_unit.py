"""
Unit tests for stage report lookup helper in chatbot/generate_reports.py.
"""
from chatbot.generate_reports import get_stage_report_config


def test_get_stage_report_config_known_and_unknown():
    cfg_mild = get_stage_report_config("MildDemented")
    assert cfg_mild["risk"] == "MILD STAGE"
    assert "GDS Stage 4" in cfg_mild["gds"]

    cfg_unknown = get_stage_report_config("NonExistentStage")
    assert cfg_unknown["risk"] == "INCONCLUSIVE"
    assert get_stage_report_config(None)["risk"] == "INCONCLUSIVE"

from chatbot.formatters import build_report_filename


def test_build_report_filename_with_scan_id():
    name = build_report_filename(scan_id=142, stage="MildDemented", date_str="20261208")
    assert name == "neuroscan_report_142_MildDemented_20261208.pdf"


def test_build_report_filename_sanitizes_stage():
    name = build_report_filename(stage="Unknown / Low Confidence", date_str="20261208")
    assert name == "neuroscan_report_Unknown_Low_Confidence_20261208.pdf"
    assert "/" not in name

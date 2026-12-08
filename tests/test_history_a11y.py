"""
Accessibility tests for scan history landmarks and CTA labels in history.html.
"""
import os


def test_history_template_landmarks_and_cta_labels():
    html = open(os.path.join("chatbot", "templates", "history.html"), "r", encoding="utf-8").read()
    assert 'role="main"' in html
    assert 'aria-label="Start a new MRI scan analysis"' in html
    assert 'aria-label="Upload your first MRI scan"' in html
    assert 'role="status"' in html

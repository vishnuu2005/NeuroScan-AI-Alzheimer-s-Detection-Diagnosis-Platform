"""
Accessibility verification tests for NeuroScan AI clinical error templates.
"""
import os


def test_error_base_template_has_alert_and_main_landmark():
    html = open(os.path.join("chatbot", "templates", "errors", "error_base.html"), "r", encoding="utf-8").read()
    assert '<main class="error-card"' in html
    assert 'role="alert"' in html
    assert 'aria-live="assertive"' in html

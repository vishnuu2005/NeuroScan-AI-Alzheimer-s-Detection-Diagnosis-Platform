"""
Accessibility and keyboard interaction tests for clinical chat input in index.html.
"""
import os


def test_index_html_binds_enter_key_on_chat_input():
    tpl_path = os.path.join("chatbot", "templates", "index.html")
    html = open(tpl_path, "r", encoding="utf-8").read()
    assert "document.getElementById('chat-input')" in html
    assert "e.key === 'Enter'" in html
    assert "sendMessage()" in html

"""
Unit tests for tools/test_groq.py CLI and missing-key handling.
"""
import tools.test_groq as test_groq


def test_groq_tool_parse_args():
    args = test_groq.parse_args(["--model", "llama-3.1-8b-instant", "--prompt", "Ping"])
    assert args.model == "llama-3.1-8b-instant"
    assert args.prompt == "Ping"


def test_groq_tool_exits_cleanly_without_api_key(monkeypatch):
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    assert test_groq.main([]) == 1

"""
Unit tests for stateless HMAC-SHA256 API bearer token generation and verification.
"""
import time
import pytest
from chatbot.auth_tokens import generate_api_token, verify_api_token


def test_generate_and_verify_valid_token():
    token = generate_api_token(user_id=42, secret_key="unit_test_secret", expires_in=600)
    assert token.count(".") == 2
    valid, payload = verify_api_token(token, secret_key="unit_test_secret")
    assert valid is True
    assert payload["sub"] == 42


def test_verify_rejects_tampered_and_wrong_secret():
    token = generate_api_token(user_id=7, secret_key="secret_a", expires_in=600)
    valid_wrong, msg_wrong = verify_api_token(token, secret_key="secret_b")
    assert valid_wrong is False
    assert "signature" in msg_wrong.lower()

    parts = token.split(".")
    tampered = f"{parts[0]}.{parts[1]}x.{parts[2]}"
    valid_tampered, _ = verify_api_token(tampered, secret_key="secret_a")
    assert valid_tampered is False


def test_verify_rejects_expired_token(monkeypatch):
    token = generate_api_token(user_id=9, secret_key="sec", expires_in=10)
    future = time.time() + 100
    monkeypatch.setattr(time, "time", lambda: future)
    valid, msg = verify_api_token(token, secret_key="sec")
    assert valid is False
    assert "expired" in msg.lower()


def test_generate_token_invalid_args():
    with pytest.raises(ValueError):
        generate_api_token(user_id=0)
    with pytest.raises(ValueError):
        generate_api_token(user_id=1, expires_in=-5)

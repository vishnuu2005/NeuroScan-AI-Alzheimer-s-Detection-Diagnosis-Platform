"""
Stateless HMAC-SHA256 API bearer token generation and expiration verification.
Provides lightweight, dependency-free signed tokens for REST API clients.
"""
import base64
import hashlib
import hmac
import json
import os
import time


def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(text: str) -> bytes:
    padding = "=" * (-len(text) % 4)
    return base64.urlsafe_b64decode(text + padding)


def generate_api_token(user_id: int, secret_key: str = None, expires_in: int = 3600) -> str:
    """Generates an HMAC-SHA256 signed token containing user_id and expiration."""
    if not isinstance(user_id, int) or user_id <= 0:
        raise ValueError("user_id must be a positive integer.")
    if expires_in <= 0:
        raise ValueError("expires_in must be positive.")

    secret = (secret_key or os.getenv("FLASK_SECRET_KEY", "neuroscan_secret_2024")).encode("utf-8")
    now = int(time.time())
    header = _b64url_encode(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode("utf-8"))
    payload = _b64url_encode(
        json.dumps({"sub": user_id, "iat": now, "exp": now + int(expires_in)}, separators=(",", ":")).encode("utf-8")
    )
    signing_input = f"{header}.{payload}".encode("ascii")
    sig = _b64url_encode(hmac.new(secret, signing_input, hashlib.sha256).digest())
    return f"{header}.{payload}.{sig}"


def verify_api_token(token: str, secret_key: str = None):
    """
    Verifies signature and expiration of an HMAC-SHA256 token.
    Returns (True, payload_dict) when valid, or (False, error_reason) when invalid/expired.
    """
    if not token or not isinstance(token, str) or token.count(".") != 2:
        return False, "Malformed token format"

    try:
        header_b64, payload_b64, sig_b64 = token.split(".")
        secret = (secret_key or os.getenv("FLASK_SECRET_KEY", "neuroscan_secret_2024")).encode("utf-8")
        signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
        expected_sig = _b64url_encode(hmac.new(secret, signing_input, hashlib.sha256).digest())

        if not hmac.compare_digest(sig_b64, expected_sig):
            return False, "Invalid token signature"

        payload = json.loads(_b64url_decode(payload_b64).decode("utf-8"))
        exp = int(payload.get("exp", 0))
        if int(time.time()) > exp:
            return False, "Token has expired"

        return True, payload
    except Exception as exc:
        return False, f"Token verification failed: {exc}"


def get_token_remaining_seconds(token: str, secret_key: str = None) -> int:
    """
    Returns remaining lifetime in seconds for a valid bearer token, or 0 if invalid/expired.
    """
    ok, result = verify_api_token(token, secret_key=secret_key)
    if not ok:
        return 0
    exp = int(result.get("exp", 0))
    return max(0, exp - int(time.time()))


def is_token_expiring_soon(token: str, threshold_seconds: int = 300, secret_key: str = None) -> bool:
    """Returns True if the token is invalid, expired, or expires within threshold_seconds."""
    return get_token_remaining_seconds(token, secret_key=secret_key) <= max(0, int(threshold_seconds))

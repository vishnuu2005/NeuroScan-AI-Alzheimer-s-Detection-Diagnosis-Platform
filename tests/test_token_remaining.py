from chatbot.auth_tokens import (
    generate_api_token,
    get_token_remaining_seconds,
    is_token_expiring_soon,
)


def test_remaining_seconds_for_valid_token():
    token = generate_api_token(user_id=7, secret_key="unit-secret", expires_in=600)
    remaining = get_token_remaining_seconds(token, secret_key="unit-secret")
    assert 590 <= remaining <= 600
    assert is_token_expiring_soon(token, threshold_seconds=300, secret_key="unit-secret") is False


def test_remaining_seconds_for_expiring_and_invalid_tokens():
    short_token = generate_api_token(user_id=7, secret_key="unit-secret", expires_in=60)
    assert is_token_expiring_soon(short_token, threshold_seconds=120, secret_key="unit-secret") is True
    assert get_token_remaining_seconds("not.a.token", secret_key="unit-secret") == 0
    assert is_token_expiring_soon("not.a.token", secret_key="unit-secret") is True

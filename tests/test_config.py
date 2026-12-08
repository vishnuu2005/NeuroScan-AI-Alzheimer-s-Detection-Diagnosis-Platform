"""
Verification tests for .env.example configuration template completeness.
"""
import os


def test_env_example_contains_required_keys():
    assert os.path.isfile(".env.example")
    content = open(".env.example", "r", encoding="utf-8").read()
    required_keys = [
        "FLASK_SECRET_KEY=",
        "SESSION_COOKIE_SECURE=",
        "SESSION_COOKIE_SAMESITE=",
        "PERMANENT_SESSION_LIFETIME=",
        "SESSION_IDLE_TIMEOUT=",
        "GROQ_API_KEY=",
        "MODEL_PATH=",
        "IN_CHANNELS=",
        "IMAGE_SIZE=",
        "PREDICTION_THRESHOLD=",
        "WAITRESS_THREADS=",
    ]
    for key in required_keys:
        assert key in content, f"Missing {key} in .env.example"

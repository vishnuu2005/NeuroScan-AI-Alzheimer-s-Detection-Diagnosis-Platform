from pathlib import Path


def test_env_example_has_valid_unique_keys():
    env_path = Path(__file__).parents[1] / ".env.example"
    lines = env_path.read_text(encoding="utf-8").splitlines()
    keys = []
    for raw in lines:
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            continue
        assert "=" in stripped, f"Invalid .env.example line: {raw}"
        key, _ = stripped.split("=", 1)
        assert key == key.strip() and key.isupper(), f"Unexpected key format: {key}"
        keys.append(key)

    assert len(keys) == len(set(keys)), "Duplicate keys found in .env.example"
    for required in ("FLASK_SECRET_KEY", "GROQ_API_KEY", "MODEL_PATH", "PORT"):
        assert required in keys

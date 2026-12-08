from pathlib import Path


def test_api_documentation_covers_bearer_and_stages():
    doc_path = Path(__file__).parents[1] / "docs" / "API_DOCUMENTATION.md"
    content = doc_path.read_text(encoding="utf-8")
    assert "Authorization: Bearer" in content
    assert "GET /api/stages" in content
    assert "GET /api/health" in content

"""
Verification tests for GitHub Actions CI workflow and pytest configuration.
"""
import os


def test_ci_workflow_exists_and_runs_pytest():
    ci_path = os.path.join(".github", "workflows", "ci.yml")
    assert os.path.isfile(ci_path)
    content = open(ci_path, "r", encoding="utf-8").read()
    assert "pull_request:" in content
    assert "requirements.txt" in content
    assert "pytest" in content
    assert "compileall" in content


def test_pytest_ini_configuration():
    assert os.path.isfile("pytest.ini")
    content = open("pytest.ini", "r", encoding="utf-8").read()
    assert "testpaths = tests" in content

"""
Deployment and WSGI configuration verification tests for NeuroScan AI.
"""
import os
import wsgi


def test_wsgi_application_callable():
    assert callable(wsgi.application)


def test_wsgi_argument_parser():
    args = wsgi.parse_args(["--host", "127.0.0.1", "--port", "8080", "--threads", "8"])
    assert args.host == "127.0.0.1"
    assert args.port == 8080
    assert args.threads == 8


def test_dockerfile_and_compose_directives():
    assert os.path.isfile("Dockerfile")
    dockerfile = open("Dockerfile", "r", encoding="utf-8").read()
    assert "FROM python:" in dockerfile
    assert "EXPOSE 5000" in dockerfile
    assert "wsgi.py" in dockerfile

    assert os.path.isfile("docker-compose.yml")
    compose = open("docker-compose.yml", "r", encoding="utf-8").read()
    assert "neuroscan:" in compose
    assert "5000:5000" in compose

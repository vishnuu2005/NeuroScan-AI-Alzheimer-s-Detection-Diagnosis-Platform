from tools.smoke_test import build_parser


def test_smoke_test_parser_defaults():
    args = build_parser().parse_args([])
    assert args.base_url.startswith("http")
    assert args.timeout == 15
    assert args.email == "tester@example.com"


def test_smoke_test_parser_overrides():
    args = build_parser().parse_args([
        "--base-url", "http://localhost:8080",
        "--email", "clinician@hospital.org",
        "--timeout", "30",
    ])
    assert args.base_url == "http://localhost:8080"
    assert args.email == "clinician@hospital.org"
    assert args.timeout == 30

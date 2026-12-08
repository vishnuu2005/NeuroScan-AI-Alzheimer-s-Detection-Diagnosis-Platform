"""
Unit tests for tools/smoke_test.py CLI parsing and synthetic MRI PNG builder.
"""
from PIL import Image
from tools.smoke_test import parse_args, build_synthetic_mri_png


def test_smoke_test_parse_args():
    args = parse_args(["--base-url", "http://localhost:8000/", "--email", "doc@clinic.org"])
    assert args.base_url == "http://localhost:8000/"
    assert args.email == "doc@clinic.org"


def test_smoke_test_synthetic_mri_png():
    buf = build_synthetic_mri_png(width=128, height=128)
    with Image.open(buf) as img:
        assert img.format == "PNG"
        assert img.size == (128, 128)

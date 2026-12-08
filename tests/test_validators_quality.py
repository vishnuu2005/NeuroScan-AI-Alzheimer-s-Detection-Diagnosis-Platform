"""
Unit tests for MRI aspect ratio and contrast variance validation helpers.
"""
from PIL import Image, ImageDraw
from chatbot.validators import check_aspect_ratio, check_image_variance


def test_check_aspect_ratio_bounds():
    ok, ratio = check_aspect_ratio(224, 224)
    assert ok is True
    assert ratio == 1.0

    bad, msg = check_aspect_ratio(800, 100, max_ratio=4.0)
    assert bad is False
    assert "aspect ratio" in msg.lower()


def test_check_image_variance_detects_blank_image():
    blank = Image.new("L", (128, 128), color=0)
    ok_blank, msg = check_image_variance(blank)
    assert ok_blank is False
    assert "contrast" in msg.lower()

    textured = Image.new("L", (128, 128), color=30)
    draw = ImageDraw.Draw(textured)
    draw.ellipse((20, 20, 108, 108), fill=200)
    ok_tex, stddev = check_image_variance(textured)
    assert ok_tex is True
    assert stddev > 10.0

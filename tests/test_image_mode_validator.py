from chatbot.validators import validate_image_dimensions_and_mode


def test_valid_mri_dimensions_and_modes():
    assert validate_image_dimensions_and_mode(224, 224, "RGB") == (True, None)
    assert validate_image_dimensions_and_mode(256, 256, "L") == (True, None)
    assert validate_image_dimensions_and_mode(512, 384, "RGBA") == (True, None)


def test_rejects_unsupported_mode_and_extreme_aspect_ratio():
    ok, msg = validate_image_dimensions_and_mode(224, 224, "CMYK")
    assert ok is False
    assert "Unsupported color mode" in msg

    ok_ratio, msg_ratio = validate_image_dimensions_and_mode(1000, 100, "RGB")
    assert ok_ratio is False
    assert "aspect ratio" in msg_ratio

"""
Unit tests for MRI format MIME type mapping in chatbot/validators.py.
"""
from chatbot.validators import get_mime_type_for_format


def test_get_mime_type_for_format():
    assert get_mime_type_for_format("png") == "image/png"
    assert get_mime_type_for_format(".JPG") == "image/jpeg"
    assert get_mime_type_for_format("webp") == "image/webp"
    assert get_mime_type_for_format("tiff") == "image/tiff"
    assert get_mime_type_for_format("exe") == "application/octet-stream"

from chatbot.validators import sanitize_upload_filename


def test_sanitize_strips_traversal_and_null_bytes():
    assert sanitize_upload_filename("../../etc/passwd\x00.png") == "passwd.png"
    assert sanitize_upload_filename(r"C:\fakepath\brain scan (1).JPG") == "brain_scan_1.jpg"


def test_sanitize_handles_empty_and_dot_names():
    assert sanitize_upload_filename("") == "scan_upload.png"
    assert sanitize_upload_filename("..") == "scan_upload.png"
    assert sanitize_upload_filename(None) == "scan_upload.png"


def test_sanitize_enforces_max_length():
    long_name = ("a" * 150) + ".tiff"
    result = sanitize_upload_filename(long_name, max_length=32)
    assert len(result) <= 32
    assert result.endswith(".tiff")

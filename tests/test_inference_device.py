"""
Unit tests for inference device and runtime configuration summary.
"""
from chatbot.inference import get_inference_device_info


def test_get_inference_device_info(monkeypatch):
    monkeypatch.setenv("IMAGE_SIZE", "256")
    monkeypatch.setenv("PREDICTION_THRESHOLD", "0.45")
    info = get_inference_device_info()
    assert info["device"] in ("cpu", "cuda")
    assert info["image_size"] == 256
    assert info["prediction_threshold"] == 0.45
    assert "torch_version" in info

"""
Unit tests for dataset augmentation and balancing in utils/augment_and_balance.py.
"""
import os
import pytest
from PIL import Image
from utils.augment_and_balance import augment_and_balance


def test_augment_and_balance_balances_minority_class(tmp_path):
    src = tmp_path / "train"
    dst = tmp_path / "train_aug"
    (src / "NonDemented").mkdir(parents=True)
    (src / "MildDemented").mkdir(parents=True)

    for i in range(3):
        Image.new("L", (64, 64), color=100 + i * 10).save(src / "NonDemented" / f"nd_{i}.png")
    Image.new("L", (64, 64), color=80).save(src / "MildDemented" / "md_0.png")

    counts = augment_and_balance(str(src), str(dst), image_size=64, seed=42)
    assert counts == {"MildDemented": 3, "NonDemented": 3}
    assert len(os.listdir(dst / "MildDemented")) == 3
    assert len(os.listdir(dst / "NonDemented")) == 3


def test_augment_and_balance_invalid_inputs(tmp_path):
    with pytest.raises(FileNotFoundError):
        augment_and_balance(str(tmp_path / "missing"), str(tmp_path / "out"))

    src = tmp_path / "empty"
    src.mkdir()
    with pytest.raises(ValueError):
        augment_and_balance(str(src), str(tmp_path / "out"))

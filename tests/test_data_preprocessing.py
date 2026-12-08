"""
Unit tests for dataset preprocessing and dynamic path resolution in utils/data_preprocessing.py.
"""
import pytest
from PIL import Image
from utils.data_preprocessing import GrayToRGB, get_data_loaders


def test_gray_to_rgb_transform():
    gray = Image.new("L", (64, 64), color=100)
    rgb = GrayToRGB()(gray)
    assert rgb.mode == "RGB"
    assert rgb.size == (64, 64)


def test_get_data_loaders_missing_dir_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        get_data_loaders(data_dir=str(tmp_path / "missing_data"))


def test_get_data_loaders_synthetic_imagefolder(tmp_path):
    for split in ("train", "test"):
        for cls_name in ("MildDemented", "NonDemented"):
            cls_dir = tmp_path / split / cls_name
            cls_dir.mkdir(parents=True)
            img = Image.new("L", (64, 64), color=128)
            img.save(cls_dir / "sample.png")

    train_loader, test_loader, classes = get_data_loaders(
        batch_size=2, image_size=64, use_augmented=False, data_dir=str(tmp_path), num_workers=0
    )
    assert classes == ["MildDemented", "NonDemented"]
    batch_x, batch_y = next(iter(train_loader))
    assert batch_x.shape == (2, 3, 64, 64)
    assert len(list(test_loader)) == 1

"""
Unit tests for ResNet parameter counting helper in models/resnet_model.py.
"""
from models.resnet_model import get_resnet2d, count_trainable_parameters


def test_count_trainable_parameters():
    frozen = get_resnet2d(num_classes=4, in_channels=3, freeze_layers=True)
    trainable_f, total_f = count_trainable_parameters(frozen)
    assert total_f > 11_000_000
    assert 0 < trainable_f < total_f

    unfrozen = get_resnet2d(num_classes=4, in_channels=3, freeze_layers=False)
    trainable_u, total_u = count_trainable_parameters(unfrozen)
    assert trainable_u == total_u

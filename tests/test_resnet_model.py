"""
Unit tests for the adaptive 2D ResNet-18 Alzheimer's classification architecture.
Validates channel configurations, classifier head variants, layer freezing, and inference determinism.
"""
import torch
import torch.nn as nn
from models.resnet_model import get_resnet2d


def test_resnet2d_forward_pass_1ch_and_3ch():
    model_1ch = get_resnet2d(num_classes=4, in_channels=1, sequential_fc=False)
    model_1ch.eval()
    with torch.inference_mode():
        out_1ch = model_1ch(torch.randn(2, 1, 224, 224))
    assert out_1ch.shape == torch.Size([2, 4])

    model_3ch = get_resnet2d(num_classes=4, in_channels=3, sequential_fc=True)
    model_3ch.eval()
    with torch.inference_mode():
        out_3ch = model_3ch(torch.randn(1, 3, 224, 224))
    assert out_3ch.shape == torch.Size([1, 4])


def test_resnet2d_layer_freezing_toggle():
    frozen_model = get_resnet2d(num_classes=4, in_channels=3, freeze_layers=True)
    assert frozen_model.conv1.weight.requires_grad is True
    assert frozen_model.layer1[0].conv2.weight.requires_grad is False
    for param in frozen_model.fc.parameters():
        assert param.requires_grad is True

    unfrozen_model = get_resnet2d(num_classes=4, in_channels=3, freeze_layers=False)
    assert unfrozen_model.layer1[0].conv2.weight.requires_grad is True


def test_resnet2d_dropout_and_eval_determinism():
    model = get_resnet2d(num_classes=4, in_channels=3, dropout_prob=0.5, sequential_fc=True)
    assert isinstance(model.fc[0], nn.Dropout)
    assert model.fc[0].p == 0.5

    model.eval()
    sample = torch.randn(1, 3, 224, 224)
    with torch.inference_mode():
        out_a = model(sample)
        out_b = model(sample)
    assert torch.allclose(out_a, out_b)

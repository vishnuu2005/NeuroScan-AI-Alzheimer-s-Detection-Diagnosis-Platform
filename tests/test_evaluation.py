"""
Unit tests for model evaluation metrics in chatbot/evaluation.py.
"""
import pytest
from chatbot.evaluation import compute_classification_metrics

CLASSES = ["MildDemented", "ModerateDemented", "NonDemented", "VeryMildDemented"]


def test_compute_classification_metrics_perfect():
    y_true = ["NonDemented", "MildDemented", "VeryMildDemented", "ModerateDemented"]
    metrics = compute_classification_metrics(y_true, y_true, labels=CLASSES)
    assert metrics["accuracy"] == 1.0
    assert metrics["macro_f1"] == 1.0
    assert metrics["per_class"]["NonDemented"]["recall"] == 1.0


def test_compute_classification_metrics_mixed():
    y_true = ["NonDemented", "NonDemented", "MildDemented", "ModerateDemented"]
    y_pred = ["NonDemented", "MildDemented", "MildDemented", "ModerateDemented"]
    metrics = compute_classification_metrics(y_true, y_pred, labels=CLASSES)
    assert metrics["accuracy"] == 0.75
    assert metrics["per_class"]["NonDemented"]["recall"] == 0.5
    assert metrics["per_class"]["MildDemented"]["precision"] == 0.5


def test_compute_classification_metrics_validation():
    with pytest.raises(ValueError):
        compute_classification_metrics(["NonDemented"], [])
    with pytest.raises(ValueError):
        compute_classification_metrics([], [])

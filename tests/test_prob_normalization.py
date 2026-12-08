from chatbot.formatters import CLINICAL_ORDER, normalize_stage_probabilities


def test_normalize_stage_probabilities_sums_to_100():
    normalized = normalize_stage_probabilities({
        "NonDemented": 0.6,
        "VeryMildDemented": 0.3,
        "MildDemented": 0.1,
    })
    assert list(normalized.keys()) == CLINICAL_ORDER
    assert normalized["ModerateDemented"] == 0.0
    assert abs(sum(normalized.values()) - 100.0) < 0.05


def test_normalize_handles_negative_nan_and_empty():
    normalized = normalize_stage_probabilities({
        "NonDemented": -5.0,
        "VeryMildDemented": float("nan"),
    })
    assert all(v == 0.0 for v in normalized.values())
    assert normalize_stage_probabilities({}) == {k: 0.0 for k in CLINICAL_ORDER}

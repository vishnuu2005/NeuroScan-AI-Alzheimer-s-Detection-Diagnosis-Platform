"""
Model evaluation metrics utilities for NeuroScan AI.
Computes accuracy, per-class precision/recall/F1, macro-F1, and confusion matrix
without fabricating or hardcoding clinical accuracy numbers.
"""


def compute_classification_metrics(y_true, y_pred, labels=None):
    """
    Computes multi-class classification metrics from true and predicted label sequences.
    """
    if len(y_true) != len(y_pred):
        raise ValueError("y_true and y_pred must have the same length.")
    if not y_true:
        raise ValueError("Evaluation sequences cannot be empty.")

    if labels is None:
        labels = sorted(set(y_true) | set(y_pred))

    label_to_idx = {lbl: idx for idx, lbl in enumerate(labels)}
    n = len(labels)
    matrix = [[0] * n for _ in range(n)]

    correct = 0
    for truth, pred in zip(y_true, y_pred):
        if truth in label_to_idx and pred in label_to_idx:
            matrix[label_to_idx[truth]][label_to_idx[pred]] += 1
        if truth == pred:
            correct += 1

    per_class = {}
    f1_scores = []
    for idx, lbl in enumerate(labels):
        tp = matrix[idx][idx]
        fp = sum(matrix[r][idx] for r in range(n) if r != idx)
        fn = sum(matrix[idx][c] for c in range(n) if c != idx)
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * precision * recall / (precision + recall)) if (precision + recall) > 0 else 0.0
        per_class[lbl] = {
            "precision": round(precision, 4),
            "recall": round(recall, 4),
            "f1": round(f1, 4),
            "support": sum(matrix[idx]),
        }
        f1_scores.append(f1)

    return {
        "accuracy": round(correct / len(y_true), 4),
        "macro_f1": round(sum(f1_scores) / len(f1_scores), 4),
        "per_class": per_class,
        "confusion_matrix": matrix,
        "labels": list(labels),
    }

"""
Visualization and Formatting Helpers for NeuroScan AI.
Provides clinical label formatting, risk tier assignment, and sanitized Chart.js datasets.
"""

CLINICAL_LABELS = {
    "NonDemented": "Non-Demented",
    "VeryMildDemented": "Very Mild Dementia",
    "MildDemented": "Mild Dementia",
    "ModerateDemented": "Moderate Dementia",
    "Uncertain": "Uncertain / Inconclusive"
}

TIER_COLORS = {
    "NonDemented": {"bg": "rgba(16, 185, 129, 0.75)", "border": "rgba(16, 185, 129, 1.0)"},
    "VeryMildDemented": {"bg": "rgba(245, 158, 11, 0.75)", "border": "rgba(245, 158, 11, 1.0)"},
    "MildDemented": {"bg": "rgba(249, 115, 22, 0.75)", "border": "rgba(249, 115, 22, 1.0)"},
    "ModerateDemented": {"bg": "rgba(239, 68, 68, 0.75)", "border": "rgba(239, 68, 68, 1.0)"},
    "Uncertain": {"bg": "rgba(100, 116, 139, 0.75)", "border": "rgba(100, 116, 139, 1.0)"}
}

CLINICAL_ORDER = ["NonDemented", "VeryMildDemented", "MildDemented", "ModerateDemented"]

def format_stage_label(stage_key):
    """Returns patient-friendly clinical terminology for raw model class key."""
    return CLINICAL_LABELS.get(stage_key, stage_key)

def get_risk_tier(stage_key):
    """Categorizes Alzheimer stage into clinical risk classification."""
    mapping = {
        "NonDemented": "low",
        "VeryMildDemented": "early",
        "MildDemented": "mild",
        "ModerateDemented": "moderate",
        "Uncertain": "unknown"
    }
    return mapping.get(stage_key, "unknown")

def get_confidence_badge(confidence):
    """Categorizes numeric confidence score into high, moderate, or low certainty tier."""
    try:
        val = max(0.0, min(100.0, float(confidence)))
    except (TypeError, ValueError):
        return "low"
    if val >= 80.0:
        return "high"
    if val >= 50.0:
        return "moderate"
    return "low"


def compute_confidence_margin(all_probs, borderline_threshold=15.0):
    """
    Computes the margin between top-1 and top-2 predicted class probabilities.
    Flags borderline predictions when the winning margin is below borderline_threshold.
    """
    if not isinstance(all_probs, dict) or not all_probs:
        return {"top_margin": 0.0, "is_borderline": True}

    scores = []
    for raw_val in all_probs.values():
        try:
            scores.append(max(0.0, min(100.0, float(raw_val))))
        except (TypeError, ValueError):
            continue

    if not scores:
        return {"top_margin": 0.0, "is_borderline": True}

    scores.sort(reverse=True)
    margin = round(scores[0] - (scores[1] if len(scores) > 1 else 0.0), 2)
    return {
        "top_margin": margin,
        "is_borderline": margin < borderline_threshold
    }


def prepare_chart_dataset(all_probs, predicted_stage=None):
    """
    Transforms raw probability dictionary into ordered, colored dataset for Chart.js.
    Aligns classes in progressive clinical severity order.
    """
    if not isinstance(all_probs, dict) or not all_probs:
        return {"labels": [], "display_labels": [], "values": [], "bg_colors": [], "border_colors": []}

    ordered_keys = [k for k in CLINICAL_ORDER if k in all_probs]
    # Include any extra keys not in standard order
    for k in all_probs:
        if k not in ordered_keys:
            ordered_keys.append(k)

    labels = []
    display_labels = []
    values = []
    bg_colors = []
    border_colors = []

    for key in ordered_keys:
        try:
            val = round(max(0.0, min(100.0, float(all_probs[key]))), 2)
        except (TypeError, ValueError):
            val = 0.0
        labels.append(str(key))
        display_labels.append(format_stage_label(key))
        values.append(val)
        tier_cfg = TIER_COLORS.get(key, {"bg": "rgba(14, 165, 233, 0.7)", "border": "rgba(56, 189, 248, 1.0)"})
        
        # If this is the winning predicted class, brighten border
        if predicted_stage and key == predicted_stage:
            bg_colors.append(tier_cfg["bg"])
            border_colors.append(tier_cfg["border"])
        else:
            # Subtle opacity for non-predicted classes
            bg_colors.append(tier_cfg["bg"].replace("0.75", "0.45"))
            border_colors.append(tier_cfg["border"].replace("1.0", "0.6"))

    return {
        "labels": labels,
        "display_labels": display_labels,
        "values": values,
        "bg_colors": bg_colors,
        "border_colors": border_colors
    }

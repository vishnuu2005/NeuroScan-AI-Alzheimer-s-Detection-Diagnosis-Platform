from chatbot.clinical_ai import classify_clinical_intent, generate_local_clinical_response


def test_classify_clinical_intent_categories():
    assert classify_clinical_intent("What memory symptoms should we watch for?") == "symptoms"
    assert classify_clinical_intent("Are there medication options?") == "treatment"
    assert classify_clinical_intent("Does diet and exercise help?") == "lifestyle"
    assert classify_clinical_intent("How can a caregiver improve home safety?") == "caregiver"
    assert classify_clinical_intent("Explain my MRI scan") == "general"


def test_classify_handles_empty_input():
    assert classify_clinical_intent("") == "general"
    assert classify_clinical_intent(None) == "general"
    resp = generate_local_clinical_response("", stage="VeryMildDemented", confidence=84.2)
    assert "GDS Stage 3" in resp

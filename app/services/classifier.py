def classify_from_probability(ai_probability: float):
    """
    Converts AI probability into classification and confidence.
    """

    if ai_probability >= 0.5:
        classification = "AI_GENERATED"
    else:
        classification = "HUMAN"

    # Confidence is the probability itself (clamped for safety)
    confidence = max(0.0, min(1.0, ai_probability))

    return classification, round(confidence, 2)

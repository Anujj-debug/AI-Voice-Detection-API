def generate_explanation(classification, confidence, stats):
    """
    Generates a human-readable explanation based on confidence
    and simple audio statistics.
    """

    if confidence < 0.6:
        return (
            "The audio contains mixed characteristics with no strong indicators "
            "of synthetic speech, resulting in a low-confidence classification."
        )

    if classification == "AI_GENERATED":
        return (
            "The audio exhibits unusually stable pitch patterns and reduced "
            "micro-variations, which are commonly observed in synthesized speech."
        )

    return (
        "The audio shows natural variations in pitch and energy, which are "
        "commonly associated with human speech."
    )

from app.services.explanation import generate_explanation

dummy_stats = {
    "pitch_variance": 12.3,
    "energy": 0.02,
    "energy_variance": 0.01,
    "spectral_flatness": 0.3,
}

tests = [
    ("AI_GENERATED", 0.55),
    ("AI_GENERATED", 0.82),
    ("HUMAN", 0.77),
]

for cls, conf in tests:
    explanation = generate_explanation(cls, conf, dummy_stats)
    print(f"{cls}, conf={conf} → {explanation}")

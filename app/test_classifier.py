from app.services.classifier import classify_from_probability

test_values = [0.12, 0.49, 0.51, 0.87]

for v in test_values:
    label, conf = classify_from_probability(v)
    print(f"Input: {v} → {label}, confidence={conf}")

import torch
import torch.nn.functional as F
from app.models.wav2vec2_model import detector


def infer_ai_probability(waveform):
    logits = detector.predict(waveform)

    probs = F.softmax(logits, dim=-1)

    # Index 0 → AI, Index 1 → Human (convention)
    ai_prob = probs[0][0].item()

    return ai_prob

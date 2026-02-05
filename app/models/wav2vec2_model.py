import torch
from transformers import Wav2Vec2Processor, Wav2Vec2ForSequenceClassification

MODEL_NAME = "facebook/wav2vec2-base-960h"


class Wav2Vec2Detector:
    def __init__(self):
        self.device = torch.device("cpu")

        self.processor = Wav2Vec2Processor.from_pretrained(MODEL_NAME)
        self.model = Wav2Vec2ForSequenceClassification.from_pretrained(
            MODEL_NAME,
            num_labels=2
        )

        self.model.to(self.device)
        self.model.eval()

    def predict(self, waveform):
        inputs = self.processor(
            waveform,
            sampling_rate=16000,
            return_tensors="pt",
            padding=True
        )

        inputs = {k: v.to(self.device) for k, v in inputs.items()}

        with torch.no_grad():
            outputs = self.model(**inputs)

        logits = outputs.logits
        return logits


# Singleton instance (IMPORTANT)
detector = Wav2Vec2Detector()

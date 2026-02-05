import base64
from app.services.audio_processor import base64_mp3_to_waveform
from app.services.model_inference import infer_ai_probability

with open("sample.mp3", "rb") as f:
    encoded = base64.b64encode(f.read()).decode("utf-8")

waveform = base64_mp3_to_waveform(encoded)

prob = infer_ai_probability(waveform)

print("AI probability:", prob)

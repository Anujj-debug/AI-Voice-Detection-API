import base64
from app.services.audio_processor import base64_mp3_to_waveform

with open("sample.mp3", "rb") as f:
    encoded = base64.b64encode(f.read()).decode("utf-8")

waveform = base64_mp3_to_waveform(encoded)

print("Waveform type:", type(waveform))
print("Waveform shape:", waveform.shape)
print("Min value:", waveform.min())
print("Max value:", waveform.max())

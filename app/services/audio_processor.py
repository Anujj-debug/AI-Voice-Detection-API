import base64
import io
import numpy as np
import librosa
from pydub import AudioSegment

TARGET_SAMPLE_RATE = 16000


def base64_audio_to_waveform(base64_audio: str) -> np.ndarray:
    try:
        # Remove possible data URI prefix
        if "," in base64_audio:
            base64_audio = base64_audio.split(",")[1]

        audio_bytes = base64.b64decode(base64_audio)

        audio = AudioSegment.from_file(io.BytesIO(audio_bytes))
        audio = audio.set_channels(1)
        audio = audio.set_frame_rate(TARGET_SAMPLE_RATE)

        samples = np.array(audio.get_array_of_samples()).astype(np.float32)
        samples /= np.iinfo(audio.array_type).max

        samples, _ = librosa.effects.trim(samples, top_db=25)

        if len(samples) < TARGET_SAMPLE_RATE:
            raise ValueError("Audio too short (<1s)")

        return samples

    except Exception as e:
        raise RuntimeError(f"Audio decoding failed: {str(e)}")

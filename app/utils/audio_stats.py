import numpy as np
import librosa


def extract_audio_stats(waveform, sr=16000):
    """
    Extracts simple signal-level statistics for explanation.
    Returns a dict of stats.
    """

    # Pitch (fundamental frequency)
    pitches, voiced_flags, _ = librosa.pyin(
        waveform,
        fmin=librosa.note_to_hz("C2"),
        fmax=librosa.note_to_hz("C7"),
    )

    pitch_variance = (
        np.nanvar(pitches) if pitches is not None else 0.0
    )

    # Energy
    energy = np.mean(waveform ** 2)
    energy_variance = np.var(waveform)

    # Spectral flatness
    flatness = np.mean(librosa.feature.spectral_flatness(y=waveform))

    return {
        "pitch_variance": float(pitch_variance),
        "energy": float(energy),
        "energy_variance": float(energy_variance),
        "spectral_flatness": float(flatness),
    }

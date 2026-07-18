import librosa
import numpy as np


class AnalyticsService:

    def analyze(self, audio_path):
        y, sr = librosa.load(audio_path, sr=None)

        duration = librosa.get_duration(y=y, sr=sr)

        tempo, _ = librosa.beat.beat_track(y=y, sr=sr)

        rms = np.mean(librosa.feature.rms(y=y))

        zcr = np.mean(librosa.feature.zero_crossing_rate(y))

        silence = np.sum(np.abs(y) < 0.01) / len(y) * 100

        return {
            "Duration": round(duration, 2),
            "Sample Rate": sr,
            "Tempo (BPM)": round(float(tempo), 2),
            "Loudness (RMS)": round(float(rms), 4),
            "Zero Crossing Rate": round(float(zcr), 4),
            "Silence (%)": round(float(silence), 2)
        }
from pathlib import Path

import librosa
import librosa.display
import matplotlib.pyplot as plt


class VisualizationService:

    def create_waveform(self, audio_path):

        audio_path = Path(audio_path)

        signal, sample_rate = librosa.load(audio_path, sr=None)

        plt.figure(figsize=(10,3))

        librosa.display.waveshow(signal, sr=sample_rate)

        plt.title("Audio Waveform")
        plt.xlabel("Time")
        plt.ylabel("Amplitude")

        image_path = audio_path.parent / "waveform.png"

        plt.savefig(image_path, bbox_inches="tight")

        plt.close()

        return image_path
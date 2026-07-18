from pathlib import Path
from pydub import AudioSegment



class AudioService:

    def create_instrumental(self, folder):

        folder = Path(folder)

        drums = AudioSegment.from_wav(folder / "drums.wav")
        bass = AudioSegment.from_wav(folder / "bass.wav")
        other = AudioSegment.from_wav(folder / "other.wav")

        instrumental = drums.overlay(bass)
        instrumental = instrumental.overlay(other)

        output = folder / "instrumental.wav"

        instrumental.export(output, format="wav")

        return output
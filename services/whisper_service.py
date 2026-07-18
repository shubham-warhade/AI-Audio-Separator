import whisper
from pathlib import Path


class WhisperService:

    def __init__(self):
        # Load model once
        self.model = whisper.load_model("base")

    def transcribe(self, audio_file):

        if not Path(audio_file).exists():
            return None

        result = self.model.transcribe(audio_file)

        return result["text"]
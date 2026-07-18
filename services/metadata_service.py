from pathlib import Path
from mutagen import File


class MetadataService:

    def get_metadata(self, audio_path):

        audio_path = Path(audio_path)

        if not audio_path.exists():
            return None

        audio = File(audio_path)

        if audio is None or audio.info is None:
            return None

        metadata = {
            "Filename": audio_path.name,
            "Extension": audio_path.suffix.upper(),
            "File Size (MB)": round(audio_path.stat().st_size / (1024 * 1024), 2),
            "Duration (sec)": round(audio.info.length, 2),
            "Sample Rate": getattr(audio.info, "sample_rate", "Unknown"),
            "Channels": getattr(audio.info, "channels", "Unknown")
        }

        return metadata
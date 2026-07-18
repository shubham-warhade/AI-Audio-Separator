from pathlib import Path


class FileService:

    def get_latest_output(self):

        output_root = Path("outputs/htdemucs")

        if not output_root.exists():
            return None

        folders = [f for f in output_root.iterdir() if f.is_dir()]

        if not folders:
            return None

        # Get latest modified folder
        latest = max(folders, key=lambda x: x.stat().st_mtime)

        return latest
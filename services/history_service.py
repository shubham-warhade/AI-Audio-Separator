from pathlib import Path
import json
from datetime import datetime


class HistoryService:

    def __init__(self):
        self.history_file = Path("history/history.json")

        self.history_file.parent.mkdir(exist_ok=True)

        if not self.history_file.exists():
            with open(self.history_file, "w") as f:
                json.dump([], f)

    def save(self, filename, processing_time):

        with open(self.history_file, "r") as f:
            history = json.load(f)

        history.append(
            {
                "filename": filename,
                "processing_time": processing_time,
                "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
            }
        )

        with open(self.history_file, "w") as f:
            json.dump(history, f, indent=4)

    def get_all(self):

        with open(self.history_file, "r") as f:
            return json.load(f)
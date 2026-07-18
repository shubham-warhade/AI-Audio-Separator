from pathlib import Path
import subprocess
import sys


class AudioSeparator:

    def __init__(self):
        self.output_dir = Path("outputs")

    def separate(self, input_file):


        command = [
            sys.executable,
            "-m",
            "demucs",
            "--out",
            str(self.output_dir),
            input_file
        ]

        process = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        print("Return Code:", process.returncode)
        print("STDOUT:")
        print(process.stdout)
        print("STDERR:")
        print(process.stderr)

        return process.returncode == 0
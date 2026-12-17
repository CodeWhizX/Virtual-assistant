
import os
import subprocess
from pathlib import Path


class FileSearch:

    def __init__(self):
        self.home = Path.home()

    def search_file(self, filename):

        matches = []

        for root, dirs, files in os.walk(self.home):

            # Skip virtual environments and hidden folders
            dirs[:] = [
                d for d in dirs
                if not d.startswith(".")
                and d not in ["venv", "node_modules", "__pycache__"]
            ]

            for file in files:

                if filename.lower() in file.lower():
                    matches.append(Path(root) / file)

                if len(matches) >= 10:
                    break

            if len(matches) >= 10:
                break

        if not matches:
            return None

        return matches

    def open_file(self, file_path):

        try:
            subprocess.Popen(["xdg-open", str(file_path)])
            return "Opening your file."

        except Exception as error:
            return f"Unable to open the file: {error}"

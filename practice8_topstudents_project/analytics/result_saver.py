import json
import os


class ResultSaver:
    def __init__(self, result, filename):
        self.result = result
        self.filename = filename

    def save_json(self):
        folder = os.path.dirname(self.filename)
        if folder:
            os.makedirs(folder, exist_ok=True)

        with open(self.filename, "w", encoding="utf-8") as file:
            json.dump(self.result, file, indent=4, ensure_ascii=False)

        print(f"Result saved to {self.filename}")

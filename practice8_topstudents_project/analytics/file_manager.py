import os


class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        print(f"File not found: {self.filename}")
        return False

    def create_output_folder(self, folder_name="output"):
        os.makedirs(folder_name, exist_ok=True)
        print(f"Output folder is ready: {folder_name}")

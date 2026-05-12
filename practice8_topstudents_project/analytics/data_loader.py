import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8-sig", newline="") as file:
                reader = csv.DictReader(file)
                self.students = list(reader)
            print(f"Loaded {len(self.students)} students")
        except FileNotFoundError:
            print(f"Cannot load data. File not found: {self.filename}")
            self.students = []

    def preview(self, n=5):
        print("Preview:")
        for student in self.students[:n]:
            print(student)

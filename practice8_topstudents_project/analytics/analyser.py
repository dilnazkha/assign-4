from collections import Counter


class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class TopStudentsAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def _to_float(self, value):
        try:
            return float(value)
        except (TypeError, ValueError):
            return 0.0

    def analyse(self):
        sorted_students = sorted(
            self.students,
            key=lambda student: (
                self._to_float(student.get("final_exam_score")),
                self._to_float(student.get("GPA")),
                self._to_float(student.get("assignment_score")),
            ),
            reverse=True,
        )

        top_10 = []
        for student in sorted_students[:10]:
            top_10.append({
                "student_id": student.get("student_id", ""),
                "GPA": self._to_float(student.get("GPA")),
                "final_exam_score": self._to_float(student.get("final_exam_score")),
                "assignment_score": self._to_float(student.get("assignment_score")),
                "study_hours_per_day": self._to_float(student.get("study_hours_per_day")),
                "sleep_hours": self._to_float(student.get("sleep_hours")),
                "country": student.get("country", ""),
                "major": student.get("major", ""),
            })

        self.result = {
            "total_students": len(self.students),
            "top_10": top_10,
        }

    def print_results(self):
        print("==============================")
        print("TOP STUDENTS ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return f"TopStudentsAnalyser: Top Students Analysis, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        countries = [student.get("country") or "Unknown" for student in self.students]
        country_counts = Counter(countries)

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3": country_counts.most_common(3),
            "all_countries": dict(country_counts),
        }

    def print_results(self):
        print("==============================")
        print("COUNTRY ANALYSIS REPORT")
        print("==============================")
        super().print_results()
        print("==============================")

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"

from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import TopStudentsAnalyser, CountryAnalyser


CSV_FILENAME = "students.csv"


def main():
    fm = FileManager(CSV_FILENAME)
    if not fm.check_file():
        return
    fm.create_output_folder()

    dl = DataLoader(CSV_FILENAME)
    dl.load()
    dl.preview()

    print("------------------------------")
    print("Running all analysers:")
    print("------------------------------")

    analysers = [
        TopStudentsAnalyser(dl.students),
        CountryAnalyser(dl.students),
    ]

    for analyser in analysers:
        print(analyser)
        analyser.analyse()
        analyser.print_results()

    saver = ResultSaver(analysers[0].result, "output/result.json")
    report = Report(analysers[0], saver)
    report.generate()


if __name__ == "__main__":
    main()

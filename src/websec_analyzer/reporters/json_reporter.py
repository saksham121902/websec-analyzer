class JSONReporter:
    def __init__(self, output_file):
        self.output_file = output_file
        self.results = []

    def add_result(self, vulnerability):
        self.results.append(vulnerability)

    def generate_report(self):
        import json
        with open(self.output_file, 'w') as f:
            json.dump(self.results, f, indent=4)

    def clear_results(self):
        self.results = []
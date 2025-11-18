class SarifReporter:
    def __init__(self, scan_results):
        self.scan_results = scan_results

    def generate_report(self):
        report = {
            "$schema": "https://raw.githubusercontent.com/OASIS/Open-Vocabulary/main/schemas/sarif-schema-2.1.0.json",
            "version": "2.1.0",
            "runs": [
                {
                    "tool": {
                        "driver": {
                            "name": "WebSec Analyzer",
                            "version": "1.0.0",
                            "informationUri": "https://github.com/yourusername/websec-analyzer",
                            "rules": self._get_rules()
                        }
                    },
                    "results": self._format_results()
                }
            ]
        }
        return report

    def _get_rules(self):
        # This method should return the rules used for scanning
        return [
            {
                "id": "A01",
                "name": "Broken Access Control",
                "shortDescription": {
                    "text": "Detects broken access control vulnerabilities."
                }
            },
            # Add other rules as needed
        ]

    def _format_results(self):
        results = []
        for result in self.scan_results:
            results.append({
                "ruleId": result['rule_id'],
                "level": result['severity'],
                "message": {
                    "text": result['message']
                },
                "locations": [{
                    "physicalLocation": {
                        "artifactLocation": {
                            "uri": result['url']
                        },
                        "region": {
                            "startLine": result['line']
                        }
                    }
                }]
            })
        return results

    def save_report(self, file_path):
        import json
        with open(file_path, 'w') as f:
            json.dump(self.generate_report(), f, indent=4)
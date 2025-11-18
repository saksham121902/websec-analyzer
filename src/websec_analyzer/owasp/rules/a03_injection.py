class InjectionVulnerabilityDetector:
    def __init__(self):
        self.vulnerable_patterns = [
            "SELECT * FROM",
            "UNION SELECT",
            "DROP TABLE",
            "INSERT INTO",
            "OR '1'='1'",
            "AND '1'='1'",
            "--",
            "' OR '1'='1' --"
        ]

    def detect(self, response_body):
        for pattern in self.vulnerable_patterns:
            if pattern in response_body:
                return True
        return False

    def report(self):
        return "Potential SQL Injection vulnerability detected."
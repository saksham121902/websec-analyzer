class VulnerabilityPatterns:
    """
    This class contains patterns used for detecting vulnerabilities
    in web applications based on the OWASP Top 10.
    """

    # Example patterns for detecting vulnerabilities
    patterns = {
        "broken_access_control": [
            r"(?i)admin",
            r"(?i)login",
            r"(?i)user",
            r"(?i)dashboard"
        ],
        "cryptographic_failures": [
            r"(?i)password",
            r"(?i)secret",
            r"(?i)token"
        ],
        "injection": [
            r"(?i)select.*from",
            r"(?i)union.*select",
            r"(?i)insert.*into"
        ],
        "insecure_design": [
            r"(?i)design",
            r"(?i)architecture"
        ],
        "security_misconfiguration": [
            r"(?i)config",
            r"(?i)settings"
        ],
        "vulnerable_and_outdated_components": [
            r"(?i)version",
            r"(?i)update"
        ],
        "ident_and_auth_failures": [
            r"(?i)login",
            r"(?i)authenticate"
        ],
        "software_and_data_integrity_failures": [
            r"(?i)integrity",
            r"(?i)checksum"
        ],
        "security_logging_and_monitoring_failures": [
            r"(?i)log",
            r"(?i)monitor"
        ],
        "server_side_request_forgery": [
            r"(?i)request",
            r"(?i)redirect"
        ]
    }

    @classmethod
    def get_patterns(cls, vulnerability_type):
        """
        Returns the patterns for a specific vulnerability type.
        """
        return cls.patterns.get(vulnerability_type, [])

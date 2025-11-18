# defaults.py

DEFAULT_CONFIG = {
    "scan_timeout": 30,
    "max_concurrent_scans": 5,
    "report_format": "json",
    "log_level": "INFO",
    "target_urls": [],
    "authentication": {
        "enabled": False,
        "type": "none",
        "credentials": {}
    },
    "vulnerabilities": {
        "enabled": True,
        "types": [
            "broken_access_control",
            "cryptographic_failures",
            "injection",
            "insecure_design",
            "security_misconfiguration",
            "vulnerable_and_outdated_components",
            "ident_and_auth_failures",
            "software_and_data_integrity_failures",
            "security_logging_and_monitoring_failures",
            "server_side_request_forgery"
        ]
    }
}
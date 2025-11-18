import unittest
from websec_analyzer.scanner import Scanner

class TestScanner(unittest.TestCase):

    def setUp(self):
        self.scanner = Scanner()

    def test_scan_for_broken_access_control(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Broken Access Control", result)

    def test_scan_for_cryptographic_failures(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Cryptographic Failures", result)

    def test_scan_for_injection(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Injection", result)

    def test_scan_for_insecure_design(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Insecure Design", result)

    def test_scan_for_security_misconfiguration(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Security Misconfiguration", result)

    def test_scan_for_vulnerable_components(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Vulnerable and Outdated Components", result)

    def test_scan_for_ident_auth_failures(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Identification and Authentication Failures", result)

    def test_scan_for_software_data_integrity_failures(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Software and Data Integrity Failures", result)

    def test_scan_for_security_logging_monitoring_failures(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Security Logging and Monitoring Failures", result)

    def test_scan_for_server_side_request_forgery(self):
        result = self.scanner.scan("http://example.com")
        self.assertIn("Server-Side Request Forgery", result)

if __name__ == '__main__':
    unittest.main()
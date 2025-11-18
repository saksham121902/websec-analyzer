import unittest
from src.websec_analyzer.owasp.rules.a01_broken_access_control import BrokenAccessControl
from src.websec_analyzer.owasp.rules.a02_cryptographic_failures import CryptographicFailures
from src.websec_analyzer.owasp.rules.a03_injection import Injection
from src.websec_analyzer.owasp.rules.a04_insecure_design import InsecureDesign
from src.websec_analyzer.owasp.rules.a05_security_misconfiguration import SecurityMisconfiguration
from src.websec_analyzer.owasp.rules.a06_vulnerable_and_outdated_components import VulnerableAndOutdatedComponents
from src.websec_analyzer.owasp.rules.a07_ident_and_auth_failures import IdentificationAndAuthenticationFailures
from src.websec_analyzer.owasp.rules.a08_software_and_data_integrity_failures import SoftwareAndDataIntegrityFailures
from src.websec_analyzer.owasp.rules.a09_security_logging_and_monitoring_failures import SecurityLoggingAndMonitoringFailures
from src.websec_analyzer.owasp.rules.a10_server_side_request_forgery import ServerSideRequestForgery

class TestOWASPRules(unittest.TestCase):

    def setUp(self):
        self.rules = [
            BrokenAccessControl(),
            CryptographicFailures(),
            Injection(),
            InsecureDesign(),
            SecurityMisconfiguration(),
            VulnerableAndOutdatedComponents(),
            IdentificationAndAuthenticationFailures(),
            SoftwareAndDataIntegrityFailures(),
            SecurityLoggingAndMonitoringFailures(),
            ServerSideRequestForgery()
        ]

    def test_rule_detection(self):
        for rule in self.rules:
            with self.subTest(rule=rule):
                self.assertTrue(rule.detect(), f"{rule.__class__.__name__} should detect vulnerabilities")

if __name__ == '__main__':
    unittest.main()
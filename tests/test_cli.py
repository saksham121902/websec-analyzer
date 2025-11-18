import unittest
from websec_analyzer.cli import main

class TestCLI(unittest.TestCase):

    def test_cli_help(self):
        """Test if the help command works correctly."""
        result = main(['--help'])
        self.assertIn('usage:', result)

    def test_cli_version(self):
        """Test if the version command returns the correct version."""
        result = main(['--version'])
        self.assertIn('Version:', result)

    def test_cli_scan(self):
        """Test if the scan command executes without errors."""
        result = main(['scan', 'http://example.com'])
        self.assertEqual(result, 0)  # Assuming 0 indicates success

if __name__ == '__main__':
    unittest.main()
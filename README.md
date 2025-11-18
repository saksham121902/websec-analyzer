# Web Application Security Analyzer

## Overview
The Web Application Security Analyzer is an automated vulnerability scanner designed to identify the OWASP Top 10 vulnerabilities in web applications. Built using Python, this tool provides a command-line interface for users to interact with the scanner and generate reports on identified vulnerabilities.

## Features
- Automated scanning for OWASP Top 10 vulnerabilities
- Command-line interface for easy interaction
- Support for multiple reporting formats (JSON, HTML, SARIF)
- Configurable settings for tailored scanning
- Example targets and configuration files for quick setup

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/websec-analyzer.git
   ```
2. Navigate to the project directory:
   ```
   cd websec-analyzer
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

## Usage
To run the scanner, use the command line interface:
```
python -m websec_analyzer.cli --target <target_url>
```
Replace `<target_url>` with the URL of the web application you want to scan.

## Configuration
Default configuration settings can be found in `src/websec_analyzer/config/defaults.py`. You can customize these settings as needed.

## Reporting
The scanner supports multiple output formats. You can specify the desired format using the `--report-format` option:
```
python -m websec_analyzer.cli --target <target_url> --report-format json
```

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.

## Acknowledgments
This project is inspired by the OWASP Top 10 vulnerabilities and aims to help developers secure their web applications.
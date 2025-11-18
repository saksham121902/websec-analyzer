class HTMLReporter:
    def __init__(self, scan_results):
        self.scan_results = scan_results

    def generate_report(self, output_file):
        with open(output_file, 'w') as file:
            file.write(self._generate_html())

    def _generate_html(self):
        html_content = """
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Web Application Security Scan Report</title>
            <style>
                body { font-family: Arial, sans-serif; }
                h1 { color: #333; }
                table { width: 100%; border-collapse: collapse; }
                th, td { padding: 8px 12px; border: 1px solid #ccc; }
                th { background-color: #f4f4f4; }
                .vulnerable { background-color: #ffcccc; }
                .safe { background-color: #ccffcc; }
            </style>
        </head>
        <body>
            <h1>Web Application Security Scan Report</h1>
            <table>
                <tr>
                    <th>Vulnerability</th>
                    <th>Description</th>
                    <th>Status</th>
                </tr>
        """
        for result in self.scan_results:
            status_class = 'vulnerable' if result['status'] == 'vulnerable' else 'safe'
            html_content += f"""
                <tr class="{status_class}">
                    <td>{result['vulnerability']}</td>
                    <td>{result['description']}</td>
                    <td>{result['status']}</td>
                </tr>
            """
        html_content += """
            </table>
        </body>
        </html>
        """
        return html_content
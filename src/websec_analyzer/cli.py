import argparse
from websec_analyzer.scanner import Scanner

def main():
    parser = argparse.ArgumentParser(description='Web Application Security Analyzer')
    parser.add_argument('target', help='Target URL to scan')
    parser.add_argument('--report', choices=['json', 'html'], help='Report format', default='json')
    
    args = parser.parse_args()
    
    scanner = Scanner(args.target)
    results = scanner.scan()
    
    if args.report == 'json':
        scanner.generate_json_report(results)
    elif args.report == 'html':
        scanner.generate_html_report(results)

if __name__ == '__main__':
    main()
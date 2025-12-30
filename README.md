# OWASP Automation Scanner

A web-based OWASP vulnerability scanner built using Python and Flask.
Users can submit a target URL via browser, perform automated security checks,
and download vulnerability reports.

## Features
- SQL Injection detection
- Broken Access Control checks
- Security Misconfiguration detection
- Web-based UI
- Downloadable TXT & JSON reports

## Tech Stack
- Python
- Flask
- Requests

## How to Run
```bash
pip install flask requests
python app.py
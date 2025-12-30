# checks/misconfig.py
import requests
from report import log_vulnerability

def check_security_headers(url):
    try:
        response = requests.get(url, timeout=5)
    except requests.exceptions.RequestException:
        log_vulnerability(
            "Server Not Reachable",
            "Info",
            "Target server is not reachable",
            url
        )
        return

    headers = response.headers

    required = [
        "X-Frame-Options",
        "Content-Security-Policy",
        "X-Content-Type-Options"
    ]

    for h in required:
        if h not in headers:
            log_vulnerability(
                "Security Misconfiguration",
                "Medium",
                "Missing security HTTP header",
                h
            )
import time
from payloads import SQL_PAYLOADS
from report import log_vulnerability
from http_client import send_request

def check_sql_injection(base_url, param):
    for payload in SQL_PAYLOADS:
        test_url = f"{base_url}?{param}={payload}"

        start = time.time()
        body, status = send_request(test_url)
        delay = time.time() - start

        if "sql" in body.lower() or "syntax" in body.lower():
            log_vulnerability(
                "SQL Injection",
                "High",
                "Possible SQL injection detected",
                test_url
            )

        if delay > 4:
            log_vulnerability(
                "Time-Based SQL Injection",
                "High",
                "Response delay indicates time-based SQL injection",
                payload
            )
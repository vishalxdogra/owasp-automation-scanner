# checks/access_control.py
from report import log_vulnerability
from http_client import send_request

def check_access_control(base_url):
    paths = ["/admin", "/dashboard"]

    for path in paths:
        body, status = send_request(base_url + path)

        if status == 200:
            log_vulnerability(
                "Broken Access Control",
                "High",
                "Unauthorized user can access restricted resources",
                base_url + path
            )
import requests

def send_request(url):
    try:
        response = requests.get(url, timeout=10)
        return response.text, response.status_code
    except Exception as e:
        return str(e), 0
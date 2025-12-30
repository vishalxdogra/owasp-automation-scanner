# report.py
import json
from datetime import datetime

results = {
    "target": "",
    "scan_time": "",
    "vulnerabilities": []
}

def init_report(target):
    results["target"] = target
    results["scan_time"] = str(datetime.now())

def log_vulnerability(name, severity, description, evidence):
    results["vulnerabilities"].append({
        "name": name,
        "severity": severity,
        "description": description,
        "evidence": evidence
    })

def generate_txt_report():
    with open("report.txt", "w") as f:
        f.write("OWASP Vulnerability Scan Report\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Target: {results['target']}\n")
        f.write(f"Scan Time: {results['scan_time']}\n\n")

        for v in results["vulnerabilities"]:
            f.write(f"[{v['severity']}] {v['name']}\n")
            f.write(f"Description: {v['description']}\n")
            f.write(f"Evidence: {v['evidence']}\n")
            f.write("-" * 40 + "\n")

def generate_json_report():
    with open("report.json", "w") as f:
        json.dump(results, f, indent=4)
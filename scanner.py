from report import init_report, generate_txt_report, generate_json_report
from checks.injection import check_sql_injection
from checks.access_control import check_access_control
from checks.misconfig import check_security_headers

TARGET = "https://activity-board-iota.vercel.app/dashboard"
init_report(TARGET)

check_sql_injection(TARGET + "/test.php", "id")
check_access_control(TARGET)
check_security_headers(TARGET)

generate_txt_report()
generate_json_report()

print("[✓] Scan completed. Reports generated.")
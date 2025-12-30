from flask import Flask, request, send_file
from report import init_report, generate_txt_report, generate_json_report
from checks.injection import check_sql_injection
from checks.access_control import check_access_control
from checks.misconfig import check_security_headers

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        target = request.form["url"]

        init_report(target)

        check_sql_injection(target + "/test.php", "id")
        check_access_control(target)
        check_security_headers(target)

        generate_txt_report()
        generate_json_report()

        return """
            <h3>Scan Completed ✅</h3>
            <a href="/download/txt">Download TXT Report</a><br><br>
            <a href="/download/json">Download JSON Report</a><br><br>
            <a href="/">Scan Another URL</a>
        """

    return """
        <h2>OWASP Automation Scanner</h2>
        <form method="post">
            <input type="text" name="url" placeholder="Enter target URL" size="50" required>
            <br><br>
            <input type="submit" value="Scan">
        </form>
    """

@app.route("/download/<filetype>")
def download_report(filetype):
    if filetype == "txt":
        return send_file("report.txt", as_attachment=True)
    elif filetype == "json":
        return send_file("report.json", as_attachment=True)
    return "Invalid file type", 400

if __name__ == "__main__":
    app.run(debug=True)
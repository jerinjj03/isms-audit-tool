import datetime

def generate_report(audit_results, maturity, path="output/audit_report.html"):
    html = f"""
    <html>
    <head><title>ISO 27001 Internal Audit Report</title></head>
    <body>
      <h1>ISO 27001 Internal Audit Report</h1>
      <p>Date: {datetime.date.today()}</p>
      <h3>Overall ISMS Maturity Score: {maturity}%</h3>

      <table border="1" cellpadding="5" cellspacing="0">
        <tr>
          <th>Control ID</th>
          <th>Name</th>
          <th>Maturity</th>
          <th>Finding</th>
          <th>Comments</th>
        </tr>
    """

    for r in audit_results:
        html += f"""
        <tr>
          <td>{r['id']}</td>
          <td>{r['name']}</td>
          <td>{r['implemented']}</td>
          <td>{r['finding']}</td>
          <td>{r['comments']}</td>
        </tr>
        """

    html += "</table></body></html>"

    with open(path, "w") as f:
        f.write(html)

    print("[+] Audit report generated →", path)

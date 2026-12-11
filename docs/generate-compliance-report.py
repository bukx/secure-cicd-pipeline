#!/usr/bin/env python3
"""Generate HTML compliance report from security scan results."""
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

def load_json(path):
    with open(path, encoding="utf-8") as report:
        return json.load(report)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--semgrep", required=True)
    p.add_argument("--gitleaks", required=True)
    p.add_argument("--trivy", required=True)
    p.add_argument("--zap")
    p.add_argument("--output", required=True)
    args = p.parse_args()

    try:
        semgrep_count = len(report_list(load_json(args.semgrep)["results"]))
        gitleaks = load_json(args.gitleaks)
        gitleaks_count = 0 if gitleaks is None else len(report_list(gitleaks))
        trivy_count = sum(
            len(report_list(result.get("Vulnerabilities", [])))
            for result in report_list(load_json(args.trivy)["Results"])
        )
        zap_count = None
        if args.zap:
            sites = report_list(load_json(args.zap)["site"])
            zap_count = sum(len(report_list(site["alerts"])) for site in sites)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as exc:
        p.exit(1, f"Could not read scan results: {exc}\n")

    summary = "FINDINGS ⚠️"
    if not any((semgrep_count, gitleaks_count, trivy_count, zap_count)):
        summary = "PASS (DAST skipped)" if zap_count is None else "PASS ✅"
    zap_findings = "—" if zap_count is None else zap_count
    zap_status = "Skipped" if zap_count is None else ("✅" if zap_count == 0 else "⚠️")

    html = f"""<!DOCTYPE html>
<html><head><title>Compliance Report</title></head>
<body style="font-family:Arial; max-width:800px; margin:40px auto;">
<h1>Pipeline Compliance Report</h1>
<p>Generated: {datetime.now(timezone.utc).isoformat()}</p>
<h2>Summary: {summary}</h2>
<table border="1" cellpadding="8" style="border-collapse:collapse;">
<tr><th>Tool</th><th>Findings</th><th>Status</th></tr>
<tr><td>Semgrep (SAST)</td><td>{semgrep_count}</td><td>{"✅" if semgrep_count==0 else "❌"}</td></tr>
<tr><td>gitleaks (Secrets)</td><td>{gitleaks_count}</td><td>{"✅" if gitleaks_count==0 else "❌"}</td></tr>
<tr><td>Trivy (Container)</td><td>{trivy_count}</td><td>{"✅" if trivy_count==0 else "❌"}</td></tr>
<tr><td>OWASP ZAP (DAST)</td><td>{zap_findings}</td><td>{zap_status}</td></tr>
</table>
</body></html>"""

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(html, encoding="utf-8")
    print(f"Report written to {args.output}")

def report_list(value):
    if not isinstance(value, list):
        raise ValueError("expected an array in scan results")
    return value


if __name__ == "__main__":
    main()

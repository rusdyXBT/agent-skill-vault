#!/usr/bin/env python3
"""
Audit Report Generator — Professional Markdown and PDF reports.

Generates OpenZeppelin/Trail of Bits style audit reports from scan results.

Usage:
    python3 report.py results.json -o report.md
    python3 report.py results.json -o report.md --pdf
    python3 report.py results.json -o report.md --project "DeFi Protocol"
"""

import argparse
import json
import os
import subprocess
import sys
from datetime import datetime


SEVERITY_ORDER = ["CRITICAL", "HIGH", "MEDIUM", "LOW", "INFORMATIONAL"]
SEVERITY_ICON = {
    "CRITICAL": "[!!!]", "HIGH": "[!!]", "MEDIUM": "[!]",
    "LOW": "[.]", "INFORMATIONAL": "[i]",
}


def _risk_level(score):
    if score >= 90:
        return "Minimal Risk"
    if score >= 70:
        return "Low Risk"
    if score >= 50:
        return "Medium Risk"
    if score >= 25:
        return "High Risk"
    return "Critical Risk"


def _recommendation(score):
    if score >= 90:
        return "No critical issues found. Continue with standard security practices."
    if score >= 70:
        return "Address HIGH findings before deployment. MEDIUM findings recommended."
    if score >= 50:
        return "Significant issues found. Address CRITICAL and HIGH findings before deployment."
    if score >= 25:
        return "Major security concerns. Do not deploy until all CRITICAL and HIGH issues are resolved."
    return "Critical security failures. Comprehensive remediation required before any deployment."


def generate_report(data, project="Unknown", client=""):
    """Generate Markdown audit report from scan results dict."""
    findings = data.get("findings", [])
    summary = data.get("summary", {})
    score = data.get("security_score", 100)
    tools = data.get("tools_used", [])
    timestamp = data.get("timestamp", datetime.now().isoformat())

    # Calculate summary if not provided
    if not summary:
        counts = {}
        for sev in SEVERITY_ORDER:
            counts[sev.lower()] = sum(1 for f in findings if f.get("severity") == sev)
        counts["total"] = len(findings)
        counts["security_score"] = score
        summary = counts

    risk = _risk_level(score)
    rec = _recommendation(score)
    date_str = timestamp[:10] if "T" in timestamp else timestamp

    # Build report
    lines = []
    lines.append(f"# Security Audit Report: {project}\n")
    lines.append(f"**Date:** {date_str}  ")
    lines.append(f"**Auditor:** Claude Code — Solidity Audit Skill v1.0.0  ")
    lines.append(f"**Tools:** {', '.join(tools)}  ")
    if client:
        lines.append(f"**Client:** {client}  ")
    lines.append("")

    # Executive Summary
    lines.append("---\n")
    lines.append("## Executive Summary\n")
    lines.append(f"**Security Score: {score}/100 — {risk}**\n")
    lines.append("| Severity | Count |")
    lines.append("|---|---|")
    for sev in SEVERITY_ORDER:
        count = summary.get(sev.lower(), 0)
        lines.append(f"| {sev} | {count} |")
    lines.append(f"| **Total** | **{summary.get('total', len(findings))}** |")
    lines.append(f"\n**Recommendation:** {rec}\n")

    # Findings Overview
    lines.append("---\n")
    lines.append("## Findings Overview\n")

    if not findings:
        lines.append("No findings detected.\n")
    else:
        lines.append("| # | ID | Title | Severity | Confidence | File |")
        lines.append("|---|---|---|---|---|---|")
        for idx, f in enumerate(sorted(findings, key=lambda x: SEVERITY_ORDER.index(x.get("severity", "INFORMATIONAL"))), 1):
            fid = f.get("id", "")
            title = f.get("title", "")[:50]
            sev = f.get("severity", "")
            conf = f"{f.get('confidence', 0):.0%}"
            file_ref = f.get("file", "")
            line_num = f.get("line", 0)
            loc = f"`{file_ref}:{line_num}`" if file_ref else ""
            lines.append(f"| {idx} | {fid} | {title} | {sev} | {conf} | {loc} |")
        lines.append("")

    # Detailed Findings
    lines.append("---\n")
    lines.append("## Detailed Findings\n")

    for sev in SEVERITY_ORDER:
        sev_findings = [f for f in findings if f.get("severity") == sev]
        if not sev_findings:
            continue

        lines.append(f"### {sev} ({len(sev_findings)})\n")

        for f in sev_findings:
            icon = SEVERITY_ICON.get(sev, "")
            lines.append(f"#### {icon} {f.get('id', '')}: {f.get('title', '')}\n")
            lines.append(f"- **Severity:** {sev}")
            lines.append(f"- **Confidence:** {f.get('confidence', 0):.0%}")
            lines.append(f"- **File:** `{f.get('file', '')}:{f.get('line', 0)}`")
            if f.get("swc"):
                lines.append(f"- **SWC:** {f['swc']}")
            if f.get("tools_agreed"):
                lines.append(f"- **Tools:** {', '.join(f['tools_agreed'])}")
            elif f.get("tool"):
                lines.append(f"- **Tool:** {f['tool']}")

            lines.append(f"\n**Description:** {f.get('description', '')}\n")

            snippet = f.get("code_snippet", "")
            if snippet:
                lines.append("```solidity")
                lines.append(snippet)
                lines.append("```\n")

            lines.append(f"**Recommendation:** {f.get('recommendation', '')}\n")
            lines.append("---\n")

    # Recommendations
    lines.append("## Recommendations\n")

    critical_high = [f for f in findings if f.get("severity") in ("CRITICAL", "HIGH")]
    medium = [f for f in findings if f.get("severity") == "MEDIUM"]
    low_info = [f for f in findings if f.get("severity") in ("LOW", "INFORMATIONAL")]

    if critical_high:
        lines.append("### Immediate (Critical & High)\n")
        for f in critical_high:
            lines.append(f"- **{f.get('id', '')}:** {f.get('recommendation', '')}")
        lines.append("")

    if medium:
        lines.append("### Short-term (Medium)\n")
        for f in medium:
            lines.append(f"- **{f.get('id', '')}:** {f.get('recommendation', '')}")
        lines.append("")

    if low_info:
        lines.append("### Long-term (Low & Informational)\n")
        for f in low_info:
            lines.append(f"- **{f.get('id', '')}:** {f.get('recommendation', '')}")
        lines.append("")

    # Appendix
    lines.append("---\n")
    lines.append("## Appendix\n")
    lines.append("### Score Formula\n")
    lines.append("```")
    lines.append("Score = 100 - (Critical x 15) - (High x 8) - (Medium x 3) - (Low x 1)")
    lines.append("```\n")
    lines.append("### Disclaimer\n")
    lines.append("This audit is a point-in-time assessment. It is not a guarantee of security. ")
    lines.append("Smart contract security requires continuous monitoring and testing.\n")
    lines.append("---\n")
    lines.append("*Generated by Claude Code — Solidity Audit Skill v1.0.0*\n")

    return "\n".join(lines)


def generate_pdf(md_path, pdf_path):
    """Convert Markdown report to PDF via pandoc or weasyprint."""
    try:
        subprocess.run(
            ["pandoc", md_path, "-o", pdf_path,
             "--pdf-engine=wkhtmltopdf",
             "-V", "geometry:margin=2.5cm"],
            check=True, capture_output=True,
        )
        return True
    except (FileNotFoundError, subprocess.CalledProcessError):
        pass

    try:
        import weasyprint
        with open(md_path) as f:
            md = f.read()
        # Basic HTML wrapping
        html = f"<html><body><pre>{md}</pre></body></html>"
        weasyprint.HTML(string=html).write_pdf(pdf_path)
        return True
    except (ImportError, Exception):
        pass

    print("[WARN] PDF generation requires pandoc or weasyprint", file=sys.stderr)
    return False


def main():
    parser = argparse.ArgumentParser(description="Audit Report Generator")
    parser.add_argument("input", help="JSON scan results file")
    parser.add_argument("-o", "--output", required=True, help="Output file path")
    parser.add_argument("--pdf", action="store_true", help="Also generate PDF")
    parser.add_argument("--project", default="Unknown Project", help="Project name")
    parser.add_argument("--client", default="", help="Client name")

    args = parser.parse_args()

    with open(args.input) as f:
        data = json.load(f)

    report = generate_report(data, project=args.project, client=args.client)

    with open(args.output, "w") as f:
        f.write(report)
    print(f"Report: {args.output}", file=sys.stderr)

    if args.pdf:
        pdf_path = args.output.rsplit(".", 1)[0] + ".pdf"
        if generate_pdf(args.output, pdf_path):
            print(f"PDF: {pdf_path}", file=sys.stderr)


if __name__ == "__main__":
    main()

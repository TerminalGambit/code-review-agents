from datetime import datetime


def generate_report(findings: list[dict], repo_name: str) -> str:
    lines = [
        f"# Code Review Report: {repo_name}",
        f"*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}*",
        "",
        f"**Total findings:** {len(findings)}",
        "",
    ]
    if not findings:
        lines.append("No issues found. The code looks clean.")
        return "\n".join(lines)
    # Summary by severity
    severity_counts = {}
    for f in findings:
        sev = f["severity"]
        severity_counts[sev] = severity_counts.get(sev, 0) + 1
    lines.append("## Summary")
    lines.append("")
    for sev in ["critical", "high", "medium", "low", "info"]:
        if sev in severity_counts:
            lines.append(f"- **{sev.upper()}**: {severity_counts[sev]}")
    lines.append("")
    lines.append("## Findings")
    lines.append("")
    for i, f in enumerate(findings, 1):
        lines.append(f"### {i}. [{f['severity'].upper()}] {f['title']}")
        lines.append(f"**File:** `{f['file']}` (lines {f['start_line']}-{f['end_line']})")
        lines.append(f"**Category:** {f['category']}")
        lines.append(f"\n{f['description']}")
        lines.append(f"\n**Suggestion:** {f['suggestion']}")
        lines.append("")
    return "\n".join(lines)

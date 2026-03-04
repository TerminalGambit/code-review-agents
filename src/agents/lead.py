from src.agents.schema import Finding, Severity

SEVERITY_ORDER = [Severity.CRITICAL, Severity.HIGH, Severity.MEDIUM, Severity.LOW, Severity.INFO]


def deduplicate_findings(findings: list[Finding]) -> list[Finding]:
    """Remove duplicate findings on the same file+line range, keeping highest severity."""
    seen: dict[tuple, Finding] = {}
    for f in findings:
        key = (f.file, f.start_line, f.end_line)
        if key not in seen or SEVERITY_ORDER.index(f.severity) < SEVERITY_ORDER.index(seen[key].severity):
            seen[key] = f
    return sorted(seen.values(), key=lambda f: SEVERITY_ORDER.index(f.severity))

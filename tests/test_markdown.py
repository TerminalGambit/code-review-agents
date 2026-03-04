from src.report.markdown import generate_report


def test_generate_report_with_findings():
    findings = [
        {"severity": "high", "category": "security", "file": "auth.py",
         "start_line": 10, "end_line": 15, "title": "SQL Injection",
         "description": "User input in query", "suggestion": "Parameterize"},
        {"severity": "low", "category": "style", "file": "utils.py",
         "start_line": 5, "end_line": 5, "title": "Poor naming",
         "description": "Variable x is unclear", "suggestion": "Use descriptive name"},
    ]
    report = generate_report(findings, repo_name="my-repo")
    assert "# Code Review Report" in report
    assert "SQL Injection" in report
    assert "auth.py" in report
    assert "HIGH" in report.upper() or "high" in report


def test_generate_report_empty():
    report = generate_report([], repo_name="clean-repo")
    assert "No issues found" in report

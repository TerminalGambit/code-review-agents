from src.agents.schema import Finding, ReviewResult, Severity


def test_finding_creation():
    f = Finding(
        severity=Severity.HIGH,
        category="security",
        file="auth.py",
        start_line=10,
        end_line=15,
        title="SQL Injection",
        description="User input passed directly to query.",
        suggestion="Use parameterized queries.",
    )
    assert f.severity == Severity.HIGH
    assert f.category == "security"


def test_review_result():
    r = ReviewResult(agent="security", findings=[])
    assert r.agent == "security"
    assert len(r.findings) == 0

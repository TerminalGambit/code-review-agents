from unittest.mock import MagicMock
from src.agents.security import SecurityReviewer
from src.agents.schema import Severity


def test_security_reviewer_parses_findings():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(
        content="""SEVERITY: high
TITLE: SQL Injection
DESCRIPTION: User input concatenated into SQL query without sanitization.
SUGGESTION: Use parameterized queries with placeholders."""
    )
    reviewer = SecurityReviewer(llm=mock_llm)
    result = reviewer.review(
        code="query = f'SELECT * FROM users WHERE id = {user_id}'",
        file="db.py",
        start_line=10,
        end_line=10,
    )
    assert len(result.findings) == 1
    assert result.findings[0].severity == Severity.HIGH
    assert "SQL" in result.findings[0].title


def test_security_reviewer_no_issues():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(content="NO_ISSUES_FOUND")
    reviewer = SecurityReviewer(llm=mock_llm)
    result = reviewer.review(code="x = 1 + 1", file="math.py", start_line=1, end_line=1)
    assert len(result.findings) == 0

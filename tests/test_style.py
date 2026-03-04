from unittest.mock import MagicMock
from src.agents.style import StyleReviewer
from src.agents.schema import Severity


def test_style_reviewer_parses_findings():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(
        content="""SEVERITY: low
TITLE: Poor variable naming
DESCRIPTION: Variable 'x' is unclear and doesn't convey purpose.
SUGGESTION: Use a descriptive name like 'user_count' or 'total_items'."""
    )
    reviewer = StyleReviewer(llm=mock_llm)
    result = reviewer.review(
        code="x = get_data()",
        file="utils.py",
        start_line=3,
        end_line=3,
    )
    assert len(result.findings) == 1
    assert result.findings[0].severity == Severity.LOW
    assert result.findings[0].category == "style"


def test_style_reviewer_no_issues():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(content="NO_ISSUES_FOUND")
    reviewer = StyleReviewer(llm=mock_llm)
    result = reviewer.review(code="user_count = get_active_users()", file="users.py", start_line=1, end_line=1)
    assert len(result.findings) == 0

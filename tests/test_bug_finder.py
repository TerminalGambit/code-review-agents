from unittest.mock import MagicMock
from src.agents.bug_finder import BugFinderReviewer
from src.agents.schema import Severity


def test_bug_finder_parses_findings():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(
        content="""SEVERITY: medium
TITLE: Off-by-one error
DESCRIPTION: Loop iterates one element past the end of the array.
SUGGESTION: Change range(len(arr)+1) to range(len(arr))."""
    )
    reviewer = BugFinderReviewer(llm=mock_llm)
    result = reviewer.review(
        code="for i in range(len(arr)+1): print(arr[i])",
        file="loop.py",
        start_line=5,
        end_line=5,
    )
    assert len(result.findings) == 1
    assert result.findings[0].severity == Severity.MEDIUM
    assert result.findings[0].category == "bugs"


def test_bug_finder_no_issues():
    mock_llm = MagicMock()
    mock_llm.invoke.return_value = MagicMock(content="NO_ISSUES_FOUND")
    reviewer = BugFinderReviewer(llm=mock_llm)
    result = reviewer.review(code="x = 1 + 1", file="math.py", start_line=1, end_line=1)
    assert len(result.findings) == 0

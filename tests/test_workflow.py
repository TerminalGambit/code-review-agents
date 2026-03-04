from unittest.mock import MagicMock
from src.graph.workflow import build_review_graph
from src.agents.schema import ReviewResult, Finding, Severity


def test_build_review_graph():
    mock_llm = MagicMock()
    graph = build_review_graph(llm=mock_llm)
    assert graph is not None


def test_lead_agent_deduplication():
    from src.agents.lead import deduplicate_findings
    f1 = Finding(severity=Severity.HIGH, category="security", file="a.py",
                 start_line=10, end_line=15, title="SQL Injection",
                 description="Concat", suggestion="Parameterize")
    f2 = Finding(severity=Severity.MEDIUM, category="bugs", file="a.py",
                 start_line=10, end_line=15, title="SQL Injection in query",
                 description="Similar concat issue", suggestion="Fix query")
    deduped = deduplicate_findings([f1, f2])
    # Should keep the higher severity one
    assert len(deduped) == 1
    assert deduped[0].severity == Severity.HIGH

from typing import TypedDict
from langgraph.graph import StateGraph, END
from src.agents.schema import ReviewResult
from src.agents.security import SecurityReviewer
from src.agents.bug_finder import BugFinderReviewer
from src.agents.style import StyleReviewer
from src.agents.lead import deduplicate_findings


class ReviewState(TypedDict):
    chunks: list[dict]
    security_results: list[ReviewResult]
    bug_results: list[ReviewResult]
    style_results: list[ReviewResult]
    final_findings: list[dict]


def build_review_graph(llm):
    """Build the fan-out/fan-in review workflow."""
    security = SecurityReviewer(llm=llm)
    bug_finder = BugFinderReviewer(llm=llm)
    style = StyleReviewer(llm=llm)

    def review_security(state):
        results = []
        for chunk in state["chunks"]:
            results.append(security.review(chunk["code"], chunk["file"], chunk["start_line"], chunk["end_line"]))
        return {"security_results": results}

    def review_bugs(state):
        results = []
        for chunk in state["chunks"]:
            results.append(bug_finder.review(chunk["code"], chunk["file"], chunk["start_line"], chunk["end_line"]))
        return {"bug_results": results}

    def review_style(state):
        results = []
        for chunk in state["chunks"]:
            results.append(style.review(chunk["code"], chunk["file"], chunk["start_line"], chunk["end_line"]))
        return {"style_results": results}

    def synthesize(state):
        all_findings = []
        for results_key in ["security_results", "bug_results", "style_results"]:
            for result in state.get(results_key, []):
                all_findings.extend(result.findings)
        deduped = deduplicate_findings(all_findings)
        return {"final_findings": [f.model_dump() for f in deduped]}

    graph = StateGraph(ReviewState)
    graph.add_node("security", review_security)
    graph.add_node("bugs", review_bugs)
    graph.add_node("style", review_style)
    graph.add_node("synthesize", synthesize)

    graph.set_entry_point("security")
    graph.add_edge("security", "bugs")
    graph.add_edge("bugs", "style")
    graph.add_edge("style", "synthesize")
    graph.add_edge("synthesize", END)

    return graph.compile()

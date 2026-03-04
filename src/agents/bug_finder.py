import yaml
from pathlib import Path
from src.agents.schema import ReviewResult
from src.agents.security import _parse_findings

PROMPT_PATH = Path(__file__).parent.parent.parent / "prompts" / "bug_finder.yaml"


def _load_prompt() -> str:
    with open(PROMPT_PATH) as f:
        return yaml.safe_load(f)["system_prompt"]


class BugFinderReviewer:
    def __init__(self, llm):
        self.llm = llm
        self.system_prompt = _load_prompt()

    def review(self, code: str, file: str, start_line: int, end_line: int) -> ReviewResult:
        prompt = f"{self.system_prompt}\n\nFile: {file} (lines {start_line}-{end_line})\n\n```\n{code}\n```"
        response = self.llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        findings = _parse_findings(content, file, start_line, end_line, category="bugs")
        return ReviewResult(agent="bug_finder", findings=findings)

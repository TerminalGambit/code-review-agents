import yaml
from pathlib import Path
from src.agents.schema import Finding, ReviewResult, Severity

PROMPT_PATH = Path(__file__).parent.parent.parent / "prompts" / "security.yaml"


def _load_prompt() -> str:
    with open(PROMPT_PATH) as f:
        return yaml.safe_load(f)["system_prompt"]


def _parse_findings(response: str, file: str, start_line: int, end_line: int, category: str = "security") -> list[Finding]:
    if "NO_ISSUES_FOUND" in response:
        return []
    findings = []
    current = {}
    for line in response.strip().split("\n"):
        line = line.strip()
        if line.startswith("SEVERITY:"):
            if current.get("title"):
                findings.append(current)
            sev = line.split(":", 1)[1].strip().lower()
            current = {"severity": sev, "file": file, "start_line": start_line, "end_line": end_line, "category": category}
        elif line.startswith("TITLE:"):
            current["title"] = line.split(":", 1)[1].strip()
        elif line.startswith("DESCRIPTION:"):
            current["description"] = line.split(":", 1)[1].strip()
        elif line.startswith("SUGGESTION:"):
            current["suggestion"] = line.split(":", 1)[1].strip()
    if current.get("title"):
        findings.append(current)
    return [
        Finding(
            severity=Severity(f.get("severity", "info")),
            category=category,
            file=f["file"],
            start_line=f["start_line"],
            end_line=f["end_line"],
            title=f.get("title", "Untitled"),
            description=f.get("description", ""),
            suggestion=f.get("suggestion", ""),
        )
        for f in findings
    ]


class SecurityReviewer:
    def __init__(self, llm):
        self.llm = llm
        self.system_prompt = _load_prompt()

    def review(self, code: str, file: str, start_line: int, end_line: int) -> ReviewResult:
        prompt = f"{self.system_prompt}\n\nFile: {file} (lines {start_line}-{end_line})\n\n```\n{code}\n```"
        response = self.llm.invoke(prompt)
        content = response.content if hasattr(response, "content") else str(response)
        findings = _parse_findings(content, file, start_line, end_line)
        return ReviewResult(agent="security", findings=findings)

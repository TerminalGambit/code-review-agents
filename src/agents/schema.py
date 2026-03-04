from enum import Enum
from pydantic import BaseModel


class Severity(str, Enum):
    CRITICAL = "critical"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"
    INFO = "info"


class Finding(BaseModel):
    severity: Severity
    category: str
    file: str
    start_line: int
    end_line: int
    title: str
    description: str
    suggestion: str


class ReviewResult(BaseModel):
    agent: str
    findings: list[Finding]

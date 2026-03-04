# Code Review Agents

Multi-agent AI code review system that uses specialized reviewers to analyze codebases for security vulnerabilities, bugs, and style issues.

## Architecture

```
                    ┌─────────────┐
                    │   CLI/Input  │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  tree-sitter │
                    │   Parser     │
                    └──────┬──────┘
                           │
              ┌────────────┼────────────┐
              │            │            │
       ┌──────▼──────┐ ┌──▼───────┐ ┌──▼──────────┐
       │  Security    │ │  Bug     │ │  Style      │
       │  Reviewer    │ │  Finder  │ │  Checker    │
       └──────┬──────┘ └──┬───────┘ └──┬──────────┘
              │            │            │
              └────────────┼────────────┘
                           │
                    ┌──────▼──────┐
                    │ Lead Agent   │
                    │ (dedup +     │
                    │  synthesize) │
                    └──────┬──────┘
                           │
                    ┌──────▼──────┐
                    │  Markdown    │
                    │  Report      │
                    └─────────────┘
```

Three specialist agents review code chunks in parallel via LangGraph, then a lead agent deduplicates findings and produces a prioritized report.

## Setup

### Prerequisites

- Python 3.11+
- [Ollama](https://ollama.ai) running locally

### Install

```bash
git clone https://github.com/TerminalGambit/code-review-agents.git
cd code-review-agents
pip install -r requirements.txt
```

### Pull an Ollama model

```bash
ollama pull mistral
```

## Usage

```bash
# Review a local repo
python cli.py /path/to/your/repo

# Use a different model
python cli.py /path/to/repo --model llama3

# Save report to file
python cli.py /path/to/repo -o report.md
```

### Example Output

See [`examples/sample-review.md`](examples/sample-review.md) for a full example report.

## How It Works

### Specialist Agents

| Agent | Focus | Looks For |
|-------|-------|-----------|
| **Security Reviewer** | OWASP Top 10 | SQL injection, XSS, hardcoded secrets, path traversal |
| **Bug Finder** | Logic errors | Off-by-one, null refs, race conditions, resource leaks |
| **Style Checker** | Maintainability | Poor naming, DRY violations, complexity, dead code |

Each agent uses a YAML prompt template (in `prompts/`) and communicates findings in a structured format parsed into Pydantic models.

### Code Parsing

tree-sitter parses source files into function-level chunks, so each agent reviews semantically meaningful units rather than arbitrary line ranges.

### Deduplication

The lead agent deduplicates findings that overlap on the same file + line range, keeping the highest-severity instance.

## Adding a New Reviewer

1. Create a prompt in `prompts/your_agent.yaml`
2. Create `src/agents/your_agent.py` following the pattern in `security.py`
3. Register it in `src/graph/workflow.py`
4. Add tests in `tests/`

## Tech Stack

- **LangGraph** — orchestrates the multi-agent review workflow
- **LangChain + Ollama** — local LLM inference
- **tree-sitter** — language-aware code parsing
- **Pydantic** — structured finding schemas
- **Click** — CLI interface

## Running Tests

```bash
python -m pytest tests/ -v
```

## License

MIT

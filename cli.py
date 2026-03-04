import click
from pathlib import Path
from src.agents.llm import get_llm
from src.parser.discovery import load_and_chunk_repo
from src.graph.workflow import build_review_graph
from src.report.markdown import generate_report


@click.command()
@click.argument("repo_path")
@click.option("--model", default="mistral", help="Ollama model name")
@click.option("--output", "-o", default=None, help="Output file path (default: stdout)")
def review(repo_path: str, model: str, output: str):
    """Review a codebase using multi-agent AI reviewers."""
    click.echo(f"Scanning {repo_path}...")
    chunks = load_and_chunk_repo(repo_path)
    click.echo(f"Found {len(chunks)} code chunks across {len(set(c['file'] for c in chunks))} files.")

    llm = get_llm(model=model)
    graph = build_review_graph(llm=llm)

    click.echo("Running review agents...")
    result = graph.invoke({
        "chunks": chunks,
        "security_results": [],
        "bug_results": [],
        "style_results": [],
        "final_findings": [],
    })

    repo_name = Path(repo_path).name
    report = generate_report(result["final_findings"], repo_name=repo_name)

    if output:
        Path(output).write_text(report)
        click.echo(f"Report saved to {output}")
    else:
        click.echo(report)


if __name__ == "__main__":
    review()

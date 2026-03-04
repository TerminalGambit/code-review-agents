from pathlib import Path
from src.parser.code_parser import detect_language, parse_functions

IGNORE_DIRS = {".git", "node_modules", "__pycache__", ".venv", "venv", "dist", "build"}


def discover_files(repo_path: str) -> list[dict]:
    """Find all code files in a repo, skipping hidden and vendor dirs."""
    root = Path(repo_path)
    files = []
    for f in root.rglob("*"):
        if any(part in IGNORE_DIRS for part in f.parts):
            continue
        if not f.is_file():
            continue
        lang = detect_language(f.name)
        if lang == "unknown":
            continue
        files.append({
            "path": str(f),
            "filename": f.name,
            "language": lang,
            "relative": str(f.relative_to(root)),
        })
    return files


def load_and_chunk_repo(repo_path: str) -> list[dict]:
    """Discover files, parse into function-level chunks."""
    files = discover_files(repo_path)
    chunks = []
    for f in files:
        code = Path(f["path"]).read_text(encoding="utf-8", errors="ignore")
        parsed = parse_functions(code, f["language"])
        for chunk in parsed:
            chunks.append({
                "file": f["relative"],
                "language": f["language"],
                **chunk,
            })
    return chunks

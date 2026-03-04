from pathlib import Path
from src.parser.discovery import discover_files, load_and_chunk_repo


def test_discover_files(tmp_path):
    (tmp_path / "main.py").write_text("print('hi')")
    (tmp_path / "test.js").write_text("console.log('hi')")
    (tmp_path / "readme.md").write_text("# Readme")
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text("")
    files = discover_files(str(tmp_path))
    names = [f["filename"] for f in files]
    assert "main.py" in names
    assert "test.js" in names
    assert "readme.md" not in names  # not a code file
    assert ".git/config" not in names  # hidden dir


def test_load_and_chunk_repo(tmp_path):
    (tmp_path / "app.py").write_text("def main():\n    print('hello')\n\ndef helper():\n    return 42\n")
    chunks = load_and_chunk_repo(str(tmp_path))
    assert len(chunks) >= 1
    assert all("file" in c for c in chunks)
    assert all("code" in c for c in chunks)

import tree_sitter_python as tspython
import tree_sitter_javascript as tsjavascript
from tree_sitter import Language, Parser

LANGUAGES = {
    "python": Language(tspython.language()),
    "javascript": Language(tsjavascript.language()),
}

EXTENSIONS = {
    ".py": "python",
    ".js": "javascript",
    ".jsx": "javascript",
    ".ts": "javascript",
    ".tsx": "javascript",
}

FUNCTION_NODE_TYPES = {
    "python": "function_definition",
    "javascript": "function_declaration",
}


def detect_language(filename: str) -> str:
    """Detect programming language from file extension."""
    for ext, lang in EXTENSIONS.items():
        if filename.endswith(ext):
            return lang
    return "unknown"


def _walk_functions(node, func_type: str, code: str) -> list[dict]:
    """Recursively walk the tree to find function nodes."""
    results = []
    if node.type == func_type:
        func_text = code[node.start_byte:node.end_byte]
        # Extract name from first identifier child
        name = "unknown"
        for child in node.children:
            if child.type == "identifier":
                name = code[child.start_byte:child.end_byte]
                break
            if child.type == "property_identifier":
                name = code[child.start_byte:child.end_byte]
                break
        results.append({
            "name": name,
            "code": func_text,
            "start_line": node.start_point[0],
            "end_line": node.end_point[0],
        })
    for child in node.children:
        results.extend(_walk_functions(child, func_type, code))
    return results


def parse_functions(code: str, language: str) -> list[dict]:
    """Parse code into function-level chunks using tree-sitter."""
    if language not in LANGUAGES:
        return [{"name": "file", "code": code, "start_line": 0, "end_line": code.count("\n")}]

    parser = Parser(LANGUAGES[language])
    tree = parser.parse(code.encode())

    func_type = FUNCTION_NODE_TYPES.get(language)
    if not func_type:
        return [{"name": "file", "code": code, "start_line": 0, "end_line": code.count("\n")}]

    chunks = _walk_functions(tree.root_node, func_type, code)

    if not chunks:
        chunks = [{"name": "file", "code": code, "start_line": 0, "end_line": code.count("\n")}]

    return chunks

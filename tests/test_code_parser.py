from src.parser.code_parser import parse_functions, detect_language


def test_detect_language_python():
    assert detect_language("main.py") == "python"


def test_detect_language_javascript():
    assert detect_language("index.js") == "javascript"


def test_detect_language_unknown():
    assert detect_language("file.xyz") == "unknown"


def test_parse_functions_python():
    code = '''
def hello():
    print("hello")

def add(a, b):
    return a + b

class Foo:
    def method(self):
        pass
'''
    chunks = parse_functions(code, "python")
    assert len(chunks) >= 2  # at least hello and add
    assert any("hello" in c["name"] for c in chunks)
    assert all("code" in c for c in chunks)
    assert all("start_line" in c for c in chunks)

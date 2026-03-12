from syntax_surgeon import formatter


def test_formatting_preserves_semantics():
    src = "def  f ():\n    return 1"
    formatted = formatter.format_code(src)
    assert "def f()" in formatted

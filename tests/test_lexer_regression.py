import pytest

from sloperator.errors import LexicalError
from sloperator.lexer import tokenize


@pytest.mark.parametrize(
    ("source", "line", "message"),
    [
        ("x = @✨", 1, "unexpected character '@'"),
        ("hallucinate(1)✨\n# comment", 2, "unexpected character '#'"),
        ("slop y = $✨", 1, "unexpected character '$'"),
        ("— comment\n$✨", 2, "unexpected character '$'"),
    ],
)
def test_unexpected_character_reports_the_character_and_line(source: str, line: int, message: str):
    with pytest.raises(LexicalError) as info:
        tokenize(source)
    assert info.value.line == line
    assert info.value.message == message
    assert str(info.value) == f"SlopLang lexical error at line {line}: {message}"

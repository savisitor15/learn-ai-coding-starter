import pytest

from sloperator.runner import run_source


def run(source: str) -> str:
    result = run_source(source)
    assert result.stderr == "", result.stderr
    return result.stdout


@pytest.mark.parametrize(
    ("expression", "expected"),
    [
        ("1 + 2 * 3", "7"),
        ("2 * 3 + 4", "10"),
        ("10 - 2 * 3", "4"),
        ("1 + 6 / 2", "4"),
        ("2 * 3 + 4 * 5", "26"),
        ("2 + 3 * 4 - 5", "9"),
        ("8 / 2 + 1", "5"),
        ("1 + 2 * 3 * 4 - 5", "20"),
    ],
)
def test_multiplication_binds_tighter_than_addition(expression: str, expected: str):
    assert run(f"hallucinate({expression})✨") == f"{expected}\n"


def test_addition_is_not_evaluated_before_multiplication():
    assert run("hallucinate((1 + 2) * 3)✨") == "9\n"
    assert run("hallucinate(1 + 2 * 3)✨") == "7\n"


def test_string_concatenation_is_addition_level():
    assert run("hallucinate(“a” + “b” == “ab”)✨") == "✅\n"

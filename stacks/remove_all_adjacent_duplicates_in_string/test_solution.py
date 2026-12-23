import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("abbaca", "ca"),
        ("azxxzy", "ay"),
    ],
)
def test_examples(s, expected):
    assert Solution().removeDuplicates(s) == expected

import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        ("ab#c", "ad#c", True),
        ("ab##", "c#d#", True),
        ("a#c", "b", False),
    ],
)
def test_examples(s, t, expected):
    assert Solution().backspaceCompare(s, t) is expected

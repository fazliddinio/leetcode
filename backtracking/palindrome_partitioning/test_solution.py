import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("aab", [["a", "a", "b"], ["aa", "b"]]),
        ("a", [["a"]]),
    ],
)
def test_examples(s, expected):
    assert Solution().partition(s) == expected

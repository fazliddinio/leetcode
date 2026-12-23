import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("abc", 3),
        ("aaa", 6),
    ],
)
def test_examples(s, expected):
    assert Solution().countSubstrings(s) == expected

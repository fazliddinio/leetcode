import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "p", "expected"),
    [
        ("aa", "a", False),
        ("aa", "a*", True),
        ("ab", ".*", True),
    ],
)
def test_examples(s, p, expected):
    assert Solution().isMatch(s, p) is expected

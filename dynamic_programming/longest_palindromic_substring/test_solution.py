import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("babad", "bab"),
        ("cbbd", "bb"),
    ],
)
def test_examples(s, expected):
    assert Solution().longestPalindrome(s) == expected

import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        ("anagram", "nagaram", True),
        ("rat", "car", False),
    ],
)
def test_examples(s, t, expected):
    assert Solution().isAnagram(s, t) is expected

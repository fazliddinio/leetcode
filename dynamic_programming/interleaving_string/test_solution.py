import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s1", "s2", "s3", "expected"),
    [
        ("aabcc", "dbbca", "aadbbcbcac", True),
        ("aabcc", "dbbca", "aadbbbaccc", False),
        ("", "", "", True),
    ],
)
def test_examples(s1, s2, s3, expected):
    assert Solution().isInterleave(s1, s2, s3) is expected

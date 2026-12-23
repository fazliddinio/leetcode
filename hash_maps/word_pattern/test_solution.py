import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("pattern", "s", "expected"),
    [
        ("abba", "dog cat cat dog", True),
        ("abba", "dog cat cat fish", False),
        ("aaaa", "dog cat cat dog", False),
    ],
)
def test_examples(pattern, s, expected):
    assert Solution().wordPattern(pattern, s) is expected

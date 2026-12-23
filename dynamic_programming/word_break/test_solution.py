import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "wordDict", "expected"),
    [
        ("leetcode", ["leet", "code"], True),
        ("applepenapple", ["apple", "pen"], True),
        ("catsandog", ["cats", "dog", "sand", "and", "cat"], False),
    ],
)
def test_examples(s, wordDict, expected):
    assert Solution().wordBreak(s, wordDict) is expected

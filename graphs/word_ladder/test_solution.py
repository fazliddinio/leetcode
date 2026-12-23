import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("beginWord", "endWord", "wordList", "expected"),
    [
        ("hit", "cog", ["hot", "dot", "dog", "lot", "log", "cog"], 5),
        ("hit", "cog", ["hot", "dot", "dog", "lot", "log"], 0),
    ],
)
def test_examples(beginWord, endWord, wordList, expected):
    assert Solution().ladderLength(beginWord, endWord, wordList) == expected

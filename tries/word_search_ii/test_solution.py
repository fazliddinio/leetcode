import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("board", "words", "expected"),
    [
        (
            [
                ["o", "a", "a", "n"],
                ["e", "t", "a", "e"],
                ["i", "h", "k", "r"],
                ["i", "f", "l", "v"],
            ],
            ["oath", "pea", "eat", "rain"],
            ["eat", "oath"],
        ),
        ([["a", "b"], ["c", "d"]], ["abcb"], []),
    ],
)
def test_examples(board, words, expected):
    assert any_order(Solution().findWords(board, words)) == any_order(expected)

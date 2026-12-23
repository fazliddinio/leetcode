import pytest
from solution import WordDictionary


@pytest.mark.parametrize(
    ("word", "found"),
    [
        ("pad", False),
        ("bad", True),
        (".ad", True),
        ("b..", True),
        ("...", True),
        ("..", False),
        ("....", False),
        ("ba", False),
    ],
)
def test_search(word, found):
    words = WordDictionary()
    for added in ("bad", "dad", "mad"):
        words.addWord(added)
    assert words.search(word) is found

import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("digits", "expected"),
    [
        ("23", ["ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf"]),
        ("2", ["a", "b", "c"]),
    ],
)
def test_examples(digits, expected):
    assert Solution().letterCombinations(digits) == expected

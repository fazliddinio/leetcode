import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("amount", "coins", "expected"),
    [
        (5, [1, 2, 5], 4),
        (3, [2], 0),
        (10, [10], 1),
    ],
)
def test_examples(amount, coins, expected):
    assert Solution().change(amount, coins) == expected

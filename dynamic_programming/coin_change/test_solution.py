import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("coins", "amount", "expected"),
    [
        ([1, 2, 5], 11, 3),
        ([2], 3, -1),
        ([1], 0, 0),
    ],
)
def test_examples(coins, amount, expected):
    assert Solution().coinChange(coins, amount) == expected

import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        ([1, 2, 3, 0, 2], 3),
        ([1], 0),
    ],
)
def test_examples(prices, expected):
    assert Solution().maxProfit(prices) == expected

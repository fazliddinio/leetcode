import pytest
from solution import StockSpanner


@pytest.mark.parametrize(
    ("prices", "expected"),
    [
        ([100, 80, 60, 70, 60, 75, 85], [1, 1, 1, 2, 1, 4, 6]),
        ([5, 5, 5], [1, 2, 3]),
        ([3, 2, 1], [1, 1, 1]),
    ],
)
def test_examples(prices, expected):
    spanner = StockSpanner()
    assert [spanner.next(price) for price in prices] == expected

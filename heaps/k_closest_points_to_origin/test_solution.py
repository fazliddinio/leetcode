import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("points", "k", "expected"),
    [
        ([[1, 3], [-2, 2]], 1, [[-2, 2]]),
        ([[3, 3], [5, -1], [-2, 4]], 2, [[3, 3], [-2, 4]]),
    ],
)
def test_examples(points, k, expected):
    assert any_order(Solution().kClosest(points, k)) == any_order(expected)

import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("heights", "expected"),
    [
        (
            [[1, 2, 2, 3, 5], [3, 2, 3, 4, 4], [2, 4, 5, 3, 1], [6, 7, 1, 4, 5], [5, 1, 1, 2, 4]],
            [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]],
        ),
        ([[1]], [[0, 0]]),
    ],
)
def test_examples(heights, expected):
    assert any_order(Solution().pacificAtlantic(heights)) == any_order(expected)

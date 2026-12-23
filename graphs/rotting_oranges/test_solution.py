import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("grid", "expected"),
    [
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 1, 1], [0, 1, 1], [1, 0, 1]], -1),
        ([[0, 2]], 0),
    ],
)
def test_examples(grid, expected):
    assert Solution().orangesRotting(grid) == expected

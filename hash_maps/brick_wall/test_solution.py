import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("wall", "expected"),
    [
        ([[1, 2, 2, 1], [3, 1, 2], [1, 3, 2], [2, 4], [3, 1, 2], [1, 3, 1, 1]], 2),
        ([[1], [1], [1]], 3),
    ],
)
def test_examples(wall, expected):
    assert Solution().leastBricks(wall) == expected

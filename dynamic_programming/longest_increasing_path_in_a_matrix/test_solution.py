import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("matrix", "expected"),
    [
        ([[9, 9, 4], [6, 6, 8], [2, 1, 1]], 4),
        ([[3, 4, 5], [3, 2, 6], [2, 2, 1]], 4),
        ([[1]], 1),
    ],
)
def test_examples(matrix, expected):
    assert Solution().longestIncreasingPath(matrix) == expected

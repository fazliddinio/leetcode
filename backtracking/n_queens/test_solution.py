import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (4, [[".Q..", "...Q", "Q...", "..Q."], ["..Q.", "Q...", "...Q", ".Q.."]]),
        (1, [["Q"]]),
    ],
)
def test_examples(n, expected):
    assert Solution().solveNQueens(n) == expected

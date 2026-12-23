import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (2, 2),
        (3, 3),
    ],
)
def test_examples(n, expected):
    assert Solution().climbStairs(n) == expected

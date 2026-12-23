import pytest
from solution import Solution


# This variant returns the two numbers themselves, not their positions.
@pytest.mark.parametrize(
    ("array", "target_sum", "expected"),
    [
        ([3, 5, -4, 8, 11, 1, -1, 6], 10, [-1, 11]),
        ([2, 7, 11, 15], 9, [2, 7]),
        ([3, 3], 6, [3, 3]),
        ([5], 10, []),
    ],
)
def test_finds_the_pair(array, target_sum, expected):
    assert sorted(Solution().twoNumberSum(array, target_sum)) == expected

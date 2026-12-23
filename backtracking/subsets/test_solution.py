import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 2, 3], [[], [1], [2], [1, 2], [3], [1, 3], [2, 3], [1, 2, 3]]),
        ([0], [[], [0]]),
    ],
)
def test_examples(nums, expected):
    assert any_order(Solution().subsets(nums)) == any_order(expected)

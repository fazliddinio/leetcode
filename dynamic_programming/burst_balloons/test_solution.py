import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([3, 1, 5, 8], 167),
        ([1, 5], 10),
    ],
)
def test_examples(nums, expected):
    assert Solution().maxCoins(nums) == expected

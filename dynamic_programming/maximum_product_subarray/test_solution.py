import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([2, 3, -2, 4], 6),
        ([-2, 0, -1], 0),
    ],
)
def test_examples(nums, expected):
    assert Solution().maxProduct(nums) == expected

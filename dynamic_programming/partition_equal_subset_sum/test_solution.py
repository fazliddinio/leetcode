import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 5, 11, 5], True),
        ([1, 2, 3, 5], False),
    ],
)
def test_examples(nums, expected):
    assert Solution().canPartition(nums) is expected

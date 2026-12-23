import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([1, 1, 1], 2, 2),
        ([1, 2, 3], 3, 2),
    ],
)
def test_examples(nums, k, expected):
    assert Solution().subarraySum(nums, k) == expected

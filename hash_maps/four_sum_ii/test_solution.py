import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums1", "nums2", "nums3", "nums4", "expected"),
    [
        ([1, 2], [-2, -1], [-1, 2], [0, 2], 2),
        ([0], [0], [0], [0], 1),
    ],
)
def test_examples(nums1, nums2, nums3, nums4, expected):
    assert Solution().fourSumCount(nums1, nums2, nums3, nums4) == expected

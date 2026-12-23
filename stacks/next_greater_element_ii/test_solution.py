import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([1, 2, 1], [2, -1, 2]),
        ([1, 2, 3, 4, 3], [2, 3, 4, -1, 4]),
    ],
)
def test_examples(nums, expected):
    assert Solution().nextGreaterElements(nums) == expected

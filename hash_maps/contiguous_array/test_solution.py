import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([0, 1], 2),
        ([0, 1, 0], 2),
        ([0, 1, 1, 1, 1, 1, 0, 0, 0], 6),
    ],
)
def test_examples(nums, expected):
    assert Solution().findMaxLength(nums) == expected

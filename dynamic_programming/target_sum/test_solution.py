import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "target", "expected"),
    [
        ([1, 1, 1, 1, 1], 3, 5),
        ([1], 1, 1),
    ],
)
def test_examples(nums, target, expected):
    assert Solution().findTargetSumWays(nums, target) == expected

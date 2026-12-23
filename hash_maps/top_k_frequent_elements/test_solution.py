import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("nums", "k", "expected"),
    [
        ([1, 1, 1, 2, 2, 3], 2, [1, 2]),
        ([1], 1, [1]),
        ([1, 2, 1, 2, 1, 2, 3, 1, 3, 2], 2, [1, 2]),
    ],
)
def test_examples(nums, k, expected):
    assert Solution().topKFrequent(nums, k) == expected

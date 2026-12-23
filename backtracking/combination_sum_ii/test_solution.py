import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("candidates", "target", "expected"),
    [
        ([10, 1, 2, 7, 6, 1, 5], 8, [[1, 1, 6], [1, 2, 5], [1, 7], [2, 6]]),
        ([2, 5, 2, 1, 2], 5, [[1, 2, 2], [5]]),
    ],
)
def test_examples(candidates, target, expected):
    assert Solution().combinationSum2(candidates, target) == expected

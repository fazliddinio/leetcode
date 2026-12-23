import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("heights", "expected"),
    [
        ([2, 1, 5, 6, 2, 3], 10),
        ([2, 4], 4),
    ],
)
def test_examples(heights, expected):
    assert Solution().largestRectangleArea(heights) == expected

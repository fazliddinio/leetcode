import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("intervals", "expected"),
    [
        ([[0, 30], [5, 10], [15, 20]], 2),
        ([[7, 10], [2, 4]], 1),
    ],
)
def test_examples(intervals, expected):
    assert Solution().minMeetingRooms(intervals) == expected

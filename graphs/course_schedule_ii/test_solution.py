import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("numCourses", "prerequisites", "expected"),
    [
        (2, [[1, 0]], [0, 1]),
        (4, [[1, 0], [2, 0], [3, 1], [3, 2]], [0, 2, 1, 3]),
        (1, [], [0]),
    ],
)
def test_examples(numCourses, prerequisites, expected):
    assert any_order(Solution().findOrder(numCourses, prerequisites)) == any_order(expected)

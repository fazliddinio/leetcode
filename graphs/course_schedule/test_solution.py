import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("numCourses", "prerequisites", "expected"),
    [
        (2, [[1, 0]], True),
        (2, [[1, 0], [0, 1]], False),
    ],
)
def test_examples(numCourses, prerequisites, expected):
    assert Solution().canFinish(numCourses, prerequisites) is expected

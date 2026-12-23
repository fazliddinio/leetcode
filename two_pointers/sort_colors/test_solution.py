import pytest
from solution import Solution


@pytest.fixture
def solution():
    return Solution()


def test_sortColors_example1(solution):
    nums = [2, 0, 2, 1, 1, 0]

    solution.sortColors(nums)

    assert nums == [0, 0, 1, 1, 2, 2]


def test_sortColors_example2(solution):
    nums = [2, 0, 1]

    solution.sortColors(nums)

    assert nums == [0, 1, 2]


def test_sortColors_all_same(solution):
    nums = [1, 1, 1]

    solution.sortColors(nums)

    assert nums == [1, 1, 1]


def test_sortColors_empty(solution):
    nums = []

    solution.sortColors(nums)

    assert nums == []

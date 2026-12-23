import pytest
from solution import Solution


@pytest.fixture
def solution():
    return Solution()


def test_moveZeroes_example1(solution):
    nums = [0, 1, 0, 3, 12]

    solution.moveZeroes(nums)

    assert nums == [1, 3, 12, 0, 0]


def test_moveZeroes_example2(solution):
    nums = [0]

    solution.moveZeroes(nums)

    assert nums == [0]


def test_moveZeroes_no_zeros(solution):
    nums = [1, 2, 3]

    solution.moveZeroes(nums)

    assert nums == [1, 2, 3]


def test_moveZeroes_all_zeros(solution):
    nums = [0, 0, 0]

    solution.moveZeroes(nums)

    assert nums == [0, 0, 0]

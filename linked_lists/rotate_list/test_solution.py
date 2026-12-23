import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "k", "expected"),
    [
        ([1, 2, 3, 4, 5], 2, [4, 5, 1, 2, 3]),
        ([0, 1, 2], 4, [2, 0, 1]),
    ],
)
def test_examples(head, k, expected):
    assert list_values(Solution().rotateRight(linked_list(ListNode, head), k)) == expected

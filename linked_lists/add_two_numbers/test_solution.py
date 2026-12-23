import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("l1", "l2", "expected"),
    [
        ([2, 4, 3], [5, 6, 4], [7, 0, 8]),
        ([0], [0], [0]),
        ([9, 9, 9, 9, 9, 9, 9], [9, 9, 9, 9], [8, 9, 9, 9, 0, 0, 0, 1]),
    ],
)
def test_examples(l1, l2, expected):
    assert (
        list_values(Solution().addTwoNumbers(linked_list(ListNode, l1), linked_list(ListNode, l2)))
        == expected
    )

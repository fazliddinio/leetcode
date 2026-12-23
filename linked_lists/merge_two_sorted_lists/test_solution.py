import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("list1", "list2", "expected"),
    [
        ([1, 2, 4], [1, 3, 4], [1, 1, 2, 3, 4, 4]),
        ([], [], []),
        ([], [0], [0]),
    ],
)
def test_examples(list1, list2, expected):
    assert (
        list_values(
            Solution().mergeTwoLists(linked_list(ListNode, list1), linked_list(ListNode, list2))
        )
        == expected
    )

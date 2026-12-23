import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]),
        ([1, 2], [2, 1]),
        ([], []),
    ],
)
def test_examples(head, expected):
    assert list_values(Solution().reverseList(linked_list(ListNode, head))) == expected

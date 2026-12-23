import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "k", "expected"),
    [
        ([1, 2, 3, 4, 5], 2, [2, 1, 4, 3, 5]),
        ([1, 2, 3, 4, 5], 3, [3, 2, 1, 4, 5]),
    ],
)
def test_examples(head, k, expected):
    assert list_values(Solution().reverseKGroup(linked_list(ListNode, head), k)) == expected

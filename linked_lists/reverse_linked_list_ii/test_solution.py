import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "left", "right", "expected"),
    [
        ([1, 2, 3, 4, 5], 2, 4, [1, 4, 3, 2, 5]),
        ([5], 1, 1, [5]),
    ],
)
def test_examples(head, left, right, expected):
    assert (
        list_values(Solution().reverseBetween(linked_list(ListNode, head), left, right)) == expected
    )

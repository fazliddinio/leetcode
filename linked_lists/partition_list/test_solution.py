import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "x", "expected"),
    [
        ([1, 4, 3, 2, 5, 2], 3, [1, 2, 2, 4, 3, 5]),
        ([2, 1], 2, [1, 2]),
    ],
)
def test_examples(head, x, expected):
    assert list_values(Solution().partition(linked_list(ListNode, head), x)) == expected

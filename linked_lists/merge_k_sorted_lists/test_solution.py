import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("lists", "expected"),
    [
        ([[1, 4, 5], [1, 3, 4], [2, 6]], [1, 1, 2, 3, 4, 4, 5, 6]),
        ([], []),
        ([[]], []),
    ],
)
def test_examples(lists, expected):
    assert (
        list_values(Solution().mergeKLists([linked_list(ListNode, item) for item in lists]))
        == expected
    )

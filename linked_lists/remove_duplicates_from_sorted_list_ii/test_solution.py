import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 2, 3, 3, 4, 4, 5], [1, 2, 5]),
        ([1, 1, 1, 2, 3], [2, 3]),
    ],
)
def test_examples(head, expected):
    assert list_values(Solution().deleteDuplicates(linked_list(ListNode, head))) == expected

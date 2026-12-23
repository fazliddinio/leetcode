import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "val", "expected"),
    [
        ([1, 2, 6, 3, 4, 5, 6], 6, [1, 2, 3, 4, 5]),
        ([], 1, []),
        ([7, 7, 7, 7], 7, []),
    ],
)
def test_examples(head, val, expected):
    assert list_values(Solution().removeElements(linked_list(ListNode, head), val)) == expected

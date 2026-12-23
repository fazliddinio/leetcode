import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 3, 4, 7, 1, 2, 6], [1, 3, 4, 1, 2, 6]),
        ([1, 2, 3, 4], [1, 2, 4]),
        ([2, 1], [2]),
    ],
)
def test_examples(head, expected):
    assert list_values(Solution().deleteMiddle(linked_list(ListNode, head))) == expected

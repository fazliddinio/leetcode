import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 2, 3, 4, 5], [1, 3, 5, 2, 4]),
        ([2, 1, 3, 5, 6, 4, 7], [2, 3, 6, 7, 1, 5, 4]),
    ],
)
def test_examples(head, expected):
    assert list_values(Solution().oddEvenList(linked_list(ListNode, head))) == expected

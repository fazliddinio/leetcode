import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("head", "expected"),
    [
        ([1, 2, 3, 4], [2, 1, 4, 3]),
        ([], []),
        ([1], [1]),
        ([1, 2, 3], [2, 1, 3]),
    ],
)
def test_examples(head, expected):
    assert list_values(Solution().swapPairs(linked_list(ListNode, head))) == expected

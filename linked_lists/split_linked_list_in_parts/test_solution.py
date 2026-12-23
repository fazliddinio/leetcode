import pytest
from helpers import linked_list, list_values
from solution import ListNode, Solution


@pytest.mark.parametrize(
    ("values", "k", "expected"),
    [
        ([1, 2, 3], 5, [[1], [2], [3], [], []]),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 3, [[1, 2, 3, 4], [5, 6, 7], [8, 9, 10]]),
        ([], 2, [[], []]),
    ],
)
def test_examples(values, k, expected):
    parts = Solution().splitListToParts(linked_list(ListNode, values), k)
    assert [list_values(part) for part in parts] == expected

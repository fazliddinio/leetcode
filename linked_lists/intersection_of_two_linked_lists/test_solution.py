import pytest
from helpers import linked_list
from solution import ListNode, Solution


def attach(values, tail):
    head = linked_list(ListNode, values)
    if head is None:
        return tail
    node = head
    while node.next:
        node = node.next
    node.next = tail
    return head


@pytest.mark.parametrize(
    ("only_a", "only_b", "shared"),
    [
        ([4, 1], [5, 6, 1], [8, 4, 5]),
        ([1, 9, 1], [3], [2, 4]),
        ([2, 6, 4], [1, 5], []),
        ([], [], [1]),
    ],
)
def test_finds_the_shared_node(only_a, only_b, shared):
    tail = linked_list(ListNode, shared)
    found = Solution().getIntersectionNode(attach(only_a, tail), attach(only_b, tail))
    assert found is tail

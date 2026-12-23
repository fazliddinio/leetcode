import pytest
from solution import Node, Solution


def build(pairs):
    nodes = [Node(value) for value, _ in pairs]
    for index, (_, random) in enumerate(pairs):
        nodes[index].next = nodes[index + 1] if index + 1 < len(nodes) else None
        nodes[index].random = None if random is None else nodes[random]
    return nodes


def walk(head):
    nodes = []
    while head:
        nodes.append(head)
        head = head.next
    return nodes


@pytest.mark.parametrize(
    "pairs",
    [
        [[7, None], [13, 0], [11, 4], [10, 2], [1, 0]],
        [[1, 1], [2, 1]],
        [[3, None], [3, 0], [3, None]],
        [],
    ],
)
def test_copy_matches_and_shares_no_nodes(pairs):
    originals = build(pairs)
    copies = walk(Solution().copyRandomList(originals[0] if originals else None))
    positions = {id(node): index for index, node in enumerate(copies)}
    assert [
        [node.val, positions[id(node.random)] if node.random else None] for node in copies
    ] == pairs
    assert not set(map(id, originals)) & set(positions)

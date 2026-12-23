from solution import Node, Solution


def chain(*values):
    nodes = [Node(value) for value in values]
    for left, right in zip(nodes, nodes[1:]):
        left.next, right.prev = right, left
    return nodes


def test_children_are_placed_after_their_parent():
    top, middle, bottom = chain(1, 2, 3, 4, 5, 6), chain(7, 8, 9, 10), chain(11, 12)
    top[2].child, middle[1].child = middle[0], bottom[0]

    node, values, previous = Solution().flatten(top[0]), [], None
    while node:
        assert node.child is None
        assert node.prev is previous
        values.append(node.val)
        previous, node = node, node.next
    assert values == [1, 2, 3, 7, 8, 11, 12, 9, 10, 4, 5, 6]


def test_empty_list():
    assert Solution().flatten(None) is None

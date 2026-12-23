from solution import Node, Solution


def build(adjacency):
    nodes = [Node(value) for value in range(1, len(adjacency) + 1)]
    for node, neighbors in zip(nodes, adjacency):
        node.neighbors = [nodes[value - 1] for value in neighbors]
    return nodes


def reachable(start):
    found, waiting = {start.val: start}, [start]
    while waiting:
        for neighbor in waiting.pop().neighbors:
            if neighbor.val not in found:
                found[neighbor.val] = neighbor
                waiting.append(neighbor)
    return found


def test_copy_has_the_same_shape_and_shares_no_nodes():
    adjacency = [[2, 4], [1, 3], [2, 4], [1, 3]]
    originals = build(adjacency)
    copies = reachable(Solution().cloneGraph(originals[0]))
    assert [[n.val for n in copies[value].neighbors] for value in range(1, 5)] == adjacency
    assert not set(map(id, originals)) & set(map(id, copies.values()))


def test_single_node_and_empty_graph():
    assert Solution().cloneGraph(Node(1)).neighbors == []
    assert Solution().cloneGraph(None) is None

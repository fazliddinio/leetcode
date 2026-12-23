"""Turns the lists used in LeetCode examples into linked lists and trees, and back again."""

from collections import deque


def linked_list(node_class, values):
    head = None
    for value in reversed(values):
        node = node_class(value)
        node.next = head
        head = node
    return head


def list_values(head):
    values = []
    while head:
        values.append(head.val)
        head = head.next
    return values


def tree(node_class, values):
    """Build a tree from level order, where None marks a missing child."""
    if not values:
        return None
    remaining = iter(values)
    root = node_class(next(remaining))
    waiting = deque([root])
    while waiting:
        node = waiting.popleft()
        for side in ("left", "right"):
            value = next(remaining, None)
            if value is not None:
                child = node_class(value)
                setattr(node, side, child)
                waiting.append(child)
    return root


def tree_values(root):
    values, waiting = [], deque([root])
    while waiting:
        node = waiting.popleft()
        values.append(node.val if node else None)
        if node:
            waiting.extend([node.left, node.right])
    while values and values[-1] is None:
        values.pop()
    return values


def any_order(value):
    """For problems that accept the answer in any order. Sorts lists at every level."""
    if isinstance(value, list):
        return sorted((any_order(item) for item in value), key=repr)
    return value

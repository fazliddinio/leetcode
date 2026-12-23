import pytest
from helpers import tree
from solution import Solution, TreeNode


def find(node, value):
    while node.val != value:
        node = node.left if value < node.val else node.right
    return node


@pytest.mark.parametrize(
    ("values", "p", "q", "expected"),
    [
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 8, 6),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 2, 4, 2),
        ([6, 2, 8, 0, 4, 7, 9, None, None, 3, 5], 3, 5, 4),
        ([2, 1], 2, 1, 2),
    ],
)
def test_examples(values, p, q, expected):
    root = tree(TreeNode, values)
    ancestor = Solution().lowestCommonAncestor(root, find(root, p), find(root, q))
    assert ancestor is find(root, expected)

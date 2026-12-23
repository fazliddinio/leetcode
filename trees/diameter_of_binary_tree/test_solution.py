import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([1, 2, 3, 4, 5], 3),
        ([1, 2], 1),
    ],
)
def test_examples(root, expected):
    assert Solution().diameterOfBinaryTree(tree(TreeNode, root)) == expected

import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "subRoot", "expected"),
    [
        ([3, 4, 5, 1, 2], [4, 1, 2], True),
        ([3, 4, 5, 1, 2, None, None, None, None, 0], [4, 1, 2], False),
    ],
)
def test_examples(root, subRoot, expected):
    assert Solution().isSubtree(tree(TreeNode, root), tree(TreeNode, subRoot)) is expected

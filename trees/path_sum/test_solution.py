import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "targetSum", "expected"),
    [
        ([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1], 22, True),
        ([1, 2, 3], 5, False),
        ([], 0, False),
    ],
)
def test_examples(root, targetSum, expected):
    assert Solution().hasPathSum(tree(TreeNode, root), targetSum) is expected

import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([1, 2, 3], 6),
        ([-10, 9, 20, None, None, 15, 7], 42),
    ],
)
def test_examples(root, expected):
    assert Solution().maxPathSum(tree(TreeNode, root)) == expected

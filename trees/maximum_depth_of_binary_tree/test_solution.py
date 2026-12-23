import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], 3),
        ([1, None, 2], 2),
    ],
)
def test_examples(root, expected):
    assert Solution().maxDepth(tree(TreeNode, root)) == expected

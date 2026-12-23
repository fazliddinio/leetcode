import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "k", "expected"),
    [
        ([3, 1, 4, None, 2], 1, 1),
        ([5, 3, 6, 2, 4, None, None, 1], 3, 3),
    ],
)
def test_examples(root, k, expected):
    assert Solution().kthSmallest(tree(TreeNode, root), k) == expected

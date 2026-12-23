import pytest
from helpers import tree, tree_values
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([4, 2, 7, 1, 3, 6, 9], [4, 7, 2, 9, 6, 3, 1]),
        ([2, 1, 3], [2, 3, 1]),
        ([], []),
    ],
)
def test_examples(root, expected):
    assert tree_values(Solution().invertTree(tree(TreeNode, root))) == expected

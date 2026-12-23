import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([2, 1, 3], True),
        ([5, 1, 4, None, None, 3, 6], False),
    ],
)
def test_examples(root, expected):
    assert Solution().isValidBST(tree(TreeNode, root)) is expected

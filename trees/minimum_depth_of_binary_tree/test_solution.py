import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([3, 9, 20, None, None, 15, 7], 2),
        ([2, None, 3, None, 4, None, 5, None, 6], 5),
    ],
)
def test_examples(root, expected):
    assert Solution().minDepth(tree(TreeNode, root)) == expected

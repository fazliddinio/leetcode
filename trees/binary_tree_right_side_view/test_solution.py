import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("root", "expected"),
    [
        ([1, 2, 3, None, 5, None, 4], [1, 3, 4]),
        ([1, 2, 3, 4, None, None, None, 5], [1, 3, 4, 5]),
        ([1, None, 3], [1, 3]),
        ([], []),
    ],
)
def test_examples(root, expected):
    assert Solution().rightSideView(tree(TreeNode, root)) == expected

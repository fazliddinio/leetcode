import pytest
from helpers import tree
from solution import Solution, TreeNode


@pytest.mark.parametrize(
    ("p", "q", "expected"),
    [
        ([1, 2, 3], [1, 2, 3], True),
        ([1, 2], [1, None, 2], False),
        ([1, 2, 1], [1, 1, 2], False),
    ],
)
def test_examples(p, q, expected):
    assert Solution().isSameTree(tree(TreeNode, p), tree(TreeNode, q)) is expected

import pytest
from helpers import tree_values
from solution import Solution


@pytest.mark.parametrize(
    ("preorder", "inorder", "expected"),
    [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7], [3, 9, 20, None, None, 15, 7]),
        ([-1], [-1], [-1]),
    ],
)
def test_examples(preorder, inorder, expected):
    assert tree_values(Solution().buildTree(preorder, inorder)) == expected

import pytest
from helpers import tree, tree_values
from solution import Codec, TreeNode


@pytest.mark.parametrize(
    "values", [[1, 2, 3, None, None, 4, 5], [], [1], [-1, None, 2, None, 3], [5, 4, None, 3]]
)
def test_round_trip(values):
    codec = Codec()
    text = codec.serialize(tree(TreeNode, values))
    assert isinstance(text, str)
    assert tree_values(codec.deserialize(text)) == values

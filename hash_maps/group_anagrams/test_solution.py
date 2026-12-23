import pytest
from helpers import any_order
from solution import Solution


@pytest.mark.parametrize(
    ("strs", "expected"),
    [
        (
            ["eat", "tea", "tan", "ate", "nat", "bat"],
            [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]],
        ),
        ([""], [[""]]),
        (["a"], [["a"]]),
    ],
)
def test_examples(strs, expected):
    assert any_order(Solution().groupAnagrams(strs)) == any_order(expected)

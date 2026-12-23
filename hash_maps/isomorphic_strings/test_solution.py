import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "t", "expected"),
    [
        ("egg", "add", True),
        ("f11", "b23", False),
        ("paper", "title", True),
    ],
)
def test_examples(s, t, expected):
    assert Solution().isIsomorphic(s, t) is expected

import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("x", "expected"),
    [
        (123, 321),
        (-123, -321),
        (120, 21),
    ],
)
def test_examples(x, expected):
    assert Solution().reverse(x) == expected

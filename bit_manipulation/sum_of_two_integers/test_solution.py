import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (1, 2, 3),
        (2, 3, 5),
    ],
)
def test_examples(a, b, expected):
    assert Solution().getSum(a, b) == expected

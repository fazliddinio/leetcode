import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (11, 3),
        (128, 1),
        (2147483645, 30),
    ],
)
def test_examples(n, expected):
    assert Solution().hammingWeight(n) == expected

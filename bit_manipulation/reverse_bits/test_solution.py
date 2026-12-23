import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "expected"),
    [
        (43261596, 964176192),
        (2147483644, 1073741822),
    ],
)
def test_examples(n, expected):
    assert Solution().reverseBits(n) == expected

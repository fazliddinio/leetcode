import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("s", "expected"),
    [
        ("12", 2),
        ("226", 3),
        ("06", 0),
    ],
)
def test_examples(s, expected):
    assert Solution().numDecodings(s) == expected

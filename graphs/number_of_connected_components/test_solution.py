import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "edges", "expected"),
    [
        (5, [[0, 1], [1, 2], [3, 4]], 2),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
    ],
)
def test_examples(n, edges, expected):
    assert Solution().countComponents(n, edges) == expected

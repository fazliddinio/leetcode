import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("n", "edges", "expected"),
    [
        (5, [[0, 1], [0, 2], [0, 3], [1, 4]], True),
        (5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]], False),
    ],
)
def test_examples(n, edges, expected):
    assert Solution().validTree(n, edges) is expected

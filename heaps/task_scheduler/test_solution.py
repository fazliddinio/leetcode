import pytest
from solution import Solution


@pytest.mark.parametrize(
    ("tasks", "n", "expected"),
    [
        (["A", "A", "A", "B", "B", "B"], 2, 8),
        (["A", "C", "A", "B", "D", "B"], 1, 6),
        (["A", "A", "A", "B", "B", "B"], 3, 10),
    ],
)
def test_examples(tasks, n, expected):
    assert Solution().leastInterval(tasks, n) == expected

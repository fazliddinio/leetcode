from solution import KthLargest


def test_examples():
    third = KthLargest(3, [4, 5, 8, 2])
    assert [third.add(value) for value in (3, 5, 10, 9, 4)] == [4, 5, 5, 8, 8]
    fourth = KthLargest(4, [7, 7, 7, 7, 8, 3])
    assert [fourth.add(value) for value in (2, 10, 9, 9)] == [7, 7, 7, 8]


def test_starts_empty():
    first = KthLargest(1, [])
    assert [first.add(value) for value in (-3, -2, -4)] == [-3, -2, -2]

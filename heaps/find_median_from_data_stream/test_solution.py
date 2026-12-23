import random
from statistics import median

from solution import MedianFinder


def test_example():
    finder = MedianFinder()
    finder.addNum(1)
    finder.addNum(2)
    assert finder.findMedian() == 1.5
    finder.addNum(3)
    assert finder.findMedian() == 2


def test_matches_the_standard_library():
    numbers = random.Random(1).choices(range(-50, 50), k=200)
    finder = MedianFinder()
    for count, number in enumerate(numbers, start=1):
        finder.addNum(number)
        assert finder.findMedian() == median(numbers[:count])

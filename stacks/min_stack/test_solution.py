from solution import MinStack


def test_example():
    stack = MinStack()
    for value in (-2, 0, -3):
        stack.push(value)
    assert stack.getMin() == -3
    stack.pop()
    assert stack.top() == 0
    assert stack.getMin() == -2


def test_repeated_minimum():
    stack = MinStack()
    for value in (1, 1, 2):
        stack.push(value)
    stack.pop()
    stack.pop()
    assert stack.getMin() == 1

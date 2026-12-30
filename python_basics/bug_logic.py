"""Bug 4: no error at all, but the answer is wrong. This is the hardest kind.

    python3 bug_logic.py
"""


def average(numbers):
    """Return the average of a list of numbers."""
    total = 0.0
    for number in numbers:
        total = total + number
        return total / len(numbers)


if __name__ == '__main__':
    print(average([2.0, 4.0, 6.0]))     # should print 4.0

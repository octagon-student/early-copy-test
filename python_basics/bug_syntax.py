"""Bug 1: Python does not even start this program. It should limit the speed to 0.5.

    python3 bug_syntax.py
"""


def limit(speed):
    """Return the speed, but never more than 0.5."""
    if speed > 0.5
        return 0.5
    return speed


if __name__ == '__main__':
    print(limit(0.3), limit(2.0))       # should print 0.3 0.5

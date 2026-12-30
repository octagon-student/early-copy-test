"""Exercise 3: two neighbors in a list, and a function from math.

    python3 path_length.py
"""
import math


def path_length(points):
    """Return how long the way is through all points. Each point is a list: [x, y]."""
    # Write your code here. math.hypot(dx, dy) is the length of one step


if __name__ == '__main__':
    print(path_length([[0, 0], [3, 4], [3, 6]]))        # should print 7.0
    print(math.hypot(3, 4))                             # should print 5.0

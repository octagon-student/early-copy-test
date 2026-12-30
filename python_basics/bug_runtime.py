"""Bug 3: it works for a while, and then it crashes. It should return the steps between positions.

    python3 bug_runtime.py
"""


def steps(positions):
    """Return how far the robot moved between each position and the next one."""
    result = []
    for i in range(len(positions)):
        result.append(positions[i + 1] - positions[i])
    return result


if __name__ == '__main__':
    print(steps([0.0, 1.0, 1.5, 3.5]))      # should print [1.0, 0.5, 2.0]

"""Python lesson: from data to a small robot program.

    python3 robot.py
"""
import math


def average(numbers):
    """Return the average of a list of numbers."""
    total = 0.0
    for number in numbers:
        total = total + number
    return total / len(numbers)


def decide(distance):
    """Return what the robot should do."""
    if distance < 0.5:
        return 'stop'
    elif distance < 1.0:
        return 'slow down'
    else:
        return 'drive'


class Robot:
    """A robot that remembers how far it drove."""

    def __init__(self, name):
        self.name = name
        self.total = 0.0

    def drive(self, meters):
        """Drive, and remember the distance."""
        self.total = self.total + meters


# The program starts here
if __name__ == '__main__':
    ranges = [2.0, 1.5, 0.4, 3.1]       # lidar distances in meters
    print('Beams:', len(ranges))
    print('Average:', average(ranges))
    for distance in ranges:
        print(distance, decide(distance))

    octagon = Robot('Octagon')
    octagon.drive(1.5)
    octagon.drive(2.0)
    print(f'{octagon.name} drove {octagon.total} meters')
    print('A quarter turn is', math.pi / 2, 'radians')

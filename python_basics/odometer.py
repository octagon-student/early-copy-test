"""Exercise 4: a class that remembers something.

    python3 odometer.py
"""


class Odometer:
    """Counts the meters that a robot drove. Backward counts too, like in a car."""

    def __init__(self):
        self.total = 0.0

    def drive(self, meters):
        """Add the distance to the total. Backward (-2.0) adds 2.0."""
        # Write your code here. abs(-2.0) is 2.0

    def reset(self):
        """Start again from zero."""
        # Write your code here


if __name__ == '__main__':
    odometer = Odometer()
    odometer.drive(1.5)
    odometer.drive(-2.0)
    print(odometer.total)       # should print 3.5

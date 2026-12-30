"""Exercise 1: if, elif, else.

    python3 battery.py
"""


def battery_state(volts):
    """Return 'full' from 26 volts, 'ok' from 24 volts, and 'low' below that."""
    # Write your code here


if __name__ == '__main__':
    for volts in [27.1, 25.0, 22.4]:
        print(volts, battery_state(volts))

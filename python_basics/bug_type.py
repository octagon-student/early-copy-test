"""Bug 2: it starts, and then it stops with an error. It should build one line of text.

    python3 bug_type.py
"""


def message(volts):
    """Return for example: Battery: 25.2 V."""
    return 'Battery: ' + volts + ' V'


if __name__ == '__main__':
    print(message(25.2))        # should print Battery: 25.2 V

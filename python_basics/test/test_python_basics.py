"""Automatic checks for the Python lesson. You don't need to change this file.

A program is skipped until you change it. Check one with, for example:

    python3 -m pytest -k battery
"""
import hashlib
import importlib.util
from pathlib import Path

import pytest

FOLDER = Path(__file__).resolve().parent.parent
ORIGINAL = {
    'battery': '1d622b2d37a88cec',
    'closest': 'fb56cee2ce77af75',
    'path_length': 'e95fcc7ea8694372',
    'odometer': 'c2a22aa08f02211a',
    'bug_syntax': '8216def96e349092',
    'bug_type': '41941e31c9c8fb01',
    'bug_runtime': 'ff7ec1e320da62cd',
    'bug_logic': 'c0683f4f37f34903',
}


def load(name):
    """Import a program, or skip the test while it is still the original."""
    file = FOLDER / f'{name}.py'
    if hashlib.sha256(file.read_bytes().replace(b'\r\n', b'\n')).hexdigest()[:16] == ORIGINAL[name]:
        pytest.skip(f'{name}.py is not changed yet')
    spec = importlib.util.spec_from_file_location(f'python_basics_{name}', file)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


@pytest.mark.parametrize('volts, state', [
    (27.1, 'full'), (26.0, 'full'), (25.9, 'ok'), (24.0, 'ok'), (23.9, 'low'), (0.0, 'low'),
])
def test_battery(volts, state):
    """The borders matter: 26.0 is full, and 24.0 is ok."""
    assert load('battery').battery_state(volts) == state


@pytest.mark.parametrize('ranges, nearest', [
    ([2.0, 0.7, 3.1], 0.7),
    ([0.4, 2.0], 0.4),
    ([2.0, 0.0, 0.7, 0.0], 0.7),        # 0.0 is no answer
    ([0.0, 0.0], 30.0),
    ([], 30.0),
])
def test_closest(ranges, nearest):
    """The nearest real answer counts."""
    assert load('closest').closest(ranges) == nearest


@pytest.mark.parametrize('points, length', [
    ([[0, 0], [3, 4]], 5.0),
    ([[0, 0], [3, 4], [3, 6]], 7.0),
    ([[1, 1], [0, 1], [1, 1]], 2.0),    # there and back is 2, not 0
    ([[5, 5]], 0.0),
])
def test_path_length(points, length):
    """All steps together."""
    assert load('path_length').path_length(points) == pytest.approx(length)


def test_odometer_adds():
    """Two drives add up."""
    odometer = load('odometer').Odometer()
    odometer.drive(1.5)
    odometer.drive(2.0)
    assert odometer.total == pytest.approx(3.5)


def test_odometer_backward():
    """Backward counts too."""
    odometer = load('odometer').Odometer()
    odometer.drive(1.5)
    odometer.drive(-2.0)
    assert odometer.total == pytest.approx(3.5)


def test_odometer_reset():
    """After a reset, it counts from zero."""
    odometer = load('odometer').Odometer()
    odometer.drive(1.5)
    odometer.reset()
    odometer.drive(1.0)
    assert odometer.total == pytest.approx(1.0)


def test_odometer_two_robots():
    """Each robot has its own total."""
    module = load('odometer')
    first, second = module.Odometer(), module.Odometer()
    first.drive(1.0)
    assert second.total == 0.0


def test_bug_syntax():
    """Fast becomes 0.5, and slow stays."""
    limit = load('bug_syntax').limit
    assert (limit(2.0), limit(0.3), limit(0.5)) == (0.5, 0.3, 0.5)


def test_bug_type():
    """One line of text."""
    assert load('bug_type').message(25.2).rstrip('.') == 'Battery: 25.2 V'


def test_bug_runtime():
    """Four positions have three steps between them."""
    steps = load('bug_runtime').steps
    assert steps([0.0, 1.0, 1.5, 3.5]) == pytest.approx([1.0, 0.5, 2.0])
    assert steps([2.0]) == []


def test_bug_logic():
    """The average of all numbers."""
    average = load('bug_logic').average
    assert average([2.0, 4.0, 6.0]) == pytest.approx(4.0)
    assert average([5.0]) == pytest.approx(5.0)

# Python for robots

From lesson 4 on, you read and write small Python programs. This page shows the parts you need, with examples from robots. You already know lists,
functions and classes? Do the [exercises](#8-your-turn), and go on to [lesson 4](04_publisher.md).

## 1. The terminal in two minutes

You typed commands in lessons 1 and 2. This is what they meant.

Every file has an address, called a **path**: `~/ros2_ws/src` is the folder `src`, inside `ros2_ws`, inside your home folder. `~` is short for your home folder.
A terminal is always in one folder, and shows it before the `$`.

| You type | What it does |
|---|---|
| `pwd` | Which folder am I in? |
| `ls` | What is in this folder? |
| `cd ros2_ws` | Go into this folder. `cd ..` goes one folder up, and `cd` alone goes home |
| **Tab** | Finishes a long name for you. Nothing happens? Press it twice to see the choices |
| **Up arrow** | Brings back your last command |
| **Ctrl+Shift+V** | Pastes. (Copy is Ctrl+Shift+C) |
| **Ctrl+C** | Stops the running program. In a terminal it does not copy |

**Try it:** open a terminal and go to the Python folder. Press Tab after a few letters of each name.

```bash
cd ~/ros2_ws/src/octagon-ros2-tutorials/python_basics
ls
```

No such folder? Your copy is older than this lesson: run [Get new lessons](03_vscode_and_github.md#7-get-new-lessons-later).

## 2. Data

Type `python3`. The `$` becomes `>>>`: now you talk to Python, and it answers at once. `exit()` brings you back.

```python
>>> name = 'Octagon'        # text, called str
>>> beams = 1081            # a whole number, int
>>> volts = 25.2            # a number with a decimal point, float
>>> moving = False          # True or False, bool
>>> volts > 24
True
>>> type(volts)
<class 'float'>
>>> f'{name} has {volts} V'
'Octagon has 25.2 V'
```

`=` stores a value under a name. `==` asks if two values are equal. The `f` before the text puts values into the curly brackets.

## 3. Lists

A list keeps many values in order. A lidar sends its distances as a list. The first number is at place **0**:

```python
>>> ranges = [2.0, 1.5, 0.4, 3.1]
>>> ranges[0]
2.0
>>> len(ranges)
4
>>> ranges[4]
IndexError: list index out of range
```

Four values have the places 0, 1, 2 and 3. There is no place 4. `ranges[-1]` is the last one.

## 4. Decisions and loops

```python
for distance in ranges:         # once for each value
    if distance < 0.5:
        print(distance, 'stop')
    elif distance < 1.0:
        print(distance, 'slow down')
    else:
        print(distance, 'drive')
```

Two rules cause most beginner errors: a **colon** ends the line, and the lines that belong to it start **four spaces** further right.

## 5. Functions

A function gives a name to a few lines, so you can use and test them again and again:

```python
def average(numbers):
    """Return the average of a list of numbers."""
    total = 0.0
    for number in numbers:
        total = total + number
    return total / len(numbers)
```

Numbers go in between the brackets, and `return` gives the answer back. `import math` brings in more functions, such as `math.hypot(3, 4)`,
and values, such as `math.pi`.

## 6. Classes

A class keeps data and functions together. Each ROS 2 program in this course is a class.

```python
class Robot:
    """A robot that remembers how far it drove."""

    def __init__(self, name):
        self.name = name
        self.total = 0.0

    def drive(self, meters):
        """Drive, and remember the distance."""
        self.total = self.total + meters


octagon = Robot('Octagon')
octagon.drive(1.5)
octagon.drive(2.0)
print(octagon.total)        # 3.5
```

`__init__` runs once, when you make a robot. `self` means "this robot": what you store in `self` is still there later.

All of this together is in [robot.py](../python_basics/robot.py). Read it, run it with `python3 robot.py`, change a number, and run it again.

## 7. How to read an error

An error is Python telling you where to look. **Start with the last line.** It says what went wrong. The line above it shows where.

```text
  File ".../bug_runtime.py", line 11, in steps
    result.append(positions[i + 1] - positions[i])
                  ~~~~~~~~~^^^^^^^
IndexError: list index out of range
```

| Kind | What happens | Example |
|---|---|---|
| Syntax error | The program does not even start | A missing colon |
| Type error | Two kinds of data don't fit together | Text + number |
| Run-time error | It works for a while, then it stops | Place 4 in a list of four |
| Logical error | No error at all, but the answer is wrong | `return` in the wrong place |

1. Read the last line, then the file and the line number.
2. Still unclear? Copy the last line into a search engine, without your own file names. Somebody had it before you.
3. Print the values just before that line: `print(i, positions)`. Often you see it at once.

**Still stuck? Ask in the [Discussions](https://github.com/MohammadAlZyout/octagon-ros2-tutorials/discussions).** A question with these three parts gets a good answer:

- **The command** you typed, and the lesson.
- **The full error**, copied as text and not as a photo. Remove passwords and anything private first.
- **What you tried**, and what you expected.

## 8. Your turn

Open `python_basics` in VS Code. Every file says what to do, and prints a small test when you run it.

| File | You write | You use |
|---|---|---|
| `battery.py` | Is the battery full, ok or low? | `if`, `elif`, `else` |
| `closest.py` | The nearest distance of a lidar | a list and `for` |
| `path_length.py` | How long is the way through all points? | places in a list, `math` |
| `odometer.py` | A counter that remembers the meters | a class and `self` |

Then repair four broken programs, one of each kind of error: `bug_syntax.py`, `bug_type.py`, `bug_runtime.py`, `bug_logic.py`. Run each one first, and say
what is wrong **before** you change it.

**Hints**

- Write one small step, run it, and then write the next one.
- In `path_length.py`, three points have two steps between them. So the loop runs `len(points) - 1` times.

Check your work. These programs need no build:

```bash
python3 -m pytest               # everything
python3 -m pytest -k battery    # only one
```

Then commit and sync, [as in lesson 3](03_vscode_and_github.md#5-send-in-your-first-change).

Next: [your first publisher](04_publisher.md).

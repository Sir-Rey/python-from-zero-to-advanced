# Lesson 8: Modules and reusable code

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/08-modules.ipynb)

## Learning objectives

- Import tools from Python's standard library.
- Create and import your own module.
- Document and test a function.

## Introduction

You have written useful functions. How do you use them in another program without copying them? Put them in a **module**.

## The idea in plain English

A **module** is a `.py` file full of tools. **Importing** it is like fetching a toolbox from the shelf. Python comes with a large collection of toolboxes, called the **standard library**.

## Why it matters

Someone has already written and tested most of the general tools you need.

## Importing

```python
import math
import statistics as st
from math import sqrt

print(math.pi)
print(st.median([7, 3, 9]))
print(sqrt(49))
```

Output:

```text
3.141592653589793
7
7.0
```

| Form | How you use it |
|---|---|
| `import math` | `math.sqrt(49)` |
| `import statistics as st` | `st.median(...)`, a shorter nickname |
| `from math import sqrt` | `sqrt(49)`, just this one tool |

Put imports at the top of your file or notebook.

## Random numbers

```python
import random

random.seed(42)
roll = random.randint(1, 6)
print(1 <= roll <= 6)

varieties = ["A", "B", "C"]
random.shuffle(varieties)
print(len(varieties))
print(random.choice(["heads", "tails"]) in ["heads", "tails"])
```

Output:

```text
True
3
True
```

**Line by line:** `randint(1, 6)` gives a whole number from 1 to 6, **including both ends**, unlike `range`. `shuffle` mixes a list, which is useful for assigning treatments to plots at random. `choice` picks one item. `seed(42)` makes the "random" results the same on every run, so that others can repeat your work.

## Your own module

**In VS Code**, make two files in the same folder. The first is `field_tools.py`:

```python exercise
def plot_area(length_m, width_m):
    """Return the area of a plot in square metres."""
    return length_m * width_m
```

The second, `report.py`, uses it:

```python exercise
import field_tools

print(field_tools.plot_area(5, 3))
```

**In Colab or another notebook**, this cell does the same. It creates the file for you, then imports it. You'll learn how writing files works in Stage 05.

```python
from pathlib import Path

Path("field_tools.py").write_text('''
def plot_area(length_m, width_m):
    """Return the area of a plot in square metres."""
    return length_m * width_m
''')

import field_tools

print(field_tools.plot_area(5, 3))
```

Output:

```text
15
```

Colab deletes such files when the session ends. Also, if you change a module after importing it in a notebook, restart the notebook to load the new version.

## Docstrings

The text in triple quotation marks is a **docstring**. It says what the function does. `help(field_tools.plot_area)` displays it, and VS Code shows it when you point at the function's name.

## Testing with assert

`assert` checks that something is true. If it is, nothing happens. If not, the program stops.

```python
def plot_area(length_m, width_m):
    """Return the area of a plot in square metres."""
    return length_m * width_m


assert plot_area(5, 3) == 15
assert plot_area(0, 3) == 0
print("All tests passed")
```

Output:

```text
All tests passed
```

A failing test looks like this:

```python error
assert 2 + 2 == 5, "The sum is wrong"
```

Output:

```text
AssertionError: The sum is wrong
```

## Code that runs only when you click ▷

Importing a module runs the whole file. To keep some code from running on import, put it under this line:

```python
def plot_area(length_m, width_m):
    return length_m * width_m


if __name__ == "__main__":
    print(plot_area(5, 3))
```

Output:

```text
15
```

Python sets `__name__` to `"__main__"` only in the file you run directly. You'll see this line in many programs.

> **Coming from R?** `import` is like `library()`, but you normally keep the prefix, as in `math.sqrt`. It is closer to writing `stats::median`.

## Common mistakes

- **Naming your file after a module you need**, such as `random.py` or `math.py`. Python loads yours instead.
- **Writing `from math import *`.** It brings in everything and can overwrite your own names.
- **Files in different folders.** Keep your module next to the script that uses it.

## Practical applications

A `field_tools.py` with your lab's unit conversions, used by every analysis.

## Exercises

**Level 1**

1. After `import statistics as st`, how do you call `mean` on `[1, 2, 3]`?
2. Which numbers can `random.randint(1, 3)` give?

**Level 2**

3. Use `statistics` to print the mean and the standard deviation (`stdev`) of `[4.2, 3.6, 5.0]`, each to 2 decimal places.
4. Write `gc_percent(sequence)` with a docstring and three `assert` tests. What should an empty sequence return? Decide, and test it.

## Challenge

5. Randomly assign the treatments `["control", "low", "high"]` to three plots in each of four blocks. Every block must contain each treatment once. Use a seed, so the layout can be repeated.

## Summary

Modules are files of tools. Import what you need, add docstrings, and test with `assert`.

## Further reading

- [The Python Tutorial: Modules](https://docs.python.org/3/tutorial/modules.html)
- [The random module](https://docs.python.org/3/library/random.html)
- [The statistics module](https://docs.python.org/3/library/statistics.html)

[← Previous](07-recursion.md) | [Stage overview](../README.md) | [Next: Stage 04 assessment →](../assessment.md)

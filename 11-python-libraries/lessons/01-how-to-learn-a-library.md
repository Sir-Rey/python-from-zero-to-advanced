# Lesson 1: How to learn a library

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/01-how-to-learn-a-library.ipynb)

## Learning objectives

- Explore an unfamiliar library.
- Read its documentation.
- Choose between libraries.

## Introduction

Nobody knows all of pandas. Experienced people know the main ideas, and how to find the rest. That skill works for every library.

## The idea in plain English

A library is like a new city. You don't memorise the map. You learn the main streets, then look up addresses when you need them.

## Why it matters

Libraries change and new ones appear. Knowing how to explore outlasts any single one.

## Explore from inside Python

### Which version do I have?

```python
import numpy as np

print(type(np.__version__).__name__)
print(int(np.__version__.split(".")[0]) >= 2)
```

Output:

```text
str
True
```

Most libraries have a `__version__`. Check it when an example from the internet doesn't work.

### What is in here?

```python
import statistics

print([name for name in dir(statistics) if name.startswith("m")])
```

Output:

```text
['math', 'mean', 'median', 'median_grouped', 'median_high', 'median_low', 'mode', 'multimode']
```

`dir` lists everything inside a module or object.

### What does this do?

```python
import statistics

print(statistics.median.__doc__.splitlines()[0])
```

Output:

```text
Return the median (middle value) of numeric data.
```

In a notebook, `statistics.median?` or `help(statistics.median)` shows the full text. In VS Code, hold the mouse over a name.

### What does it expect?

```python
import inspect


def seeds_needed(area_m2, plants_per_m2, germination=0.9):
    return area_m2 * plants_per_m2 / germination


print(inspect.signature(seeds_needed))
```

Output:

```text
(area_m2, plants_per_m2, germination=0.9)
```

### What did I get back?

```python
import numpy as np

result = np.array([[1, 2, 3], [4, 5, 6]])
print(type(result).__name__)
print(result.shape)
```

Output:

```text
ndarray
(2, 3)
```

When something surprises you, ask two questions: what **type** is it, and what **shape** is it?

## Try it small first

```python
import numpy as np

tiny = np.array([4.0, np.nan, 6.0])
print(tiny.mean())
print(np.nanmean(tiny))
```

Output:

```text
nan
5.0
```

`nan` means "not a number", and it marks a missing value. Three numbers were enough to learn how `mean` treats it. Test on data whose answer you know before you use 10,000 rows.

## Usual nicknames

```python
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

print([module.__name__ for module in (np, pd, plt, sns)])
```

Output:

```text
['numpy', 'pandas', 'matplotlib.pyplot', 'seaborn']
```

Everyone uses these short names, so you should too.

## Reading documentation

Good libraries have four kinds of page:

| Page | Read it when |
|---|---|
| Getting started | You are new |
| User guide | You want to understand an idea |
| Examples or gallery | You know what you want, but not what it's called |
| API reference | You need the exact options of a function |

**For each new library, find out:** what problem does it solve? What is its main object? (NumPy has the array, pandas has the DataFrame.) How do I get my data in and out?

## Is it worth using?

| Question | Good sign |
|---|---|
| Is it maintained? | A release within the last year |
| Is it documented? | A user guide with examples |
| Do others use it? | Many answers online |
| Do I need it? | It replaces more than a few lines of your code |

## Keep experiments repeatable

```python
import numpy as np

rng = np.random.default_rng(seed=42)
first = rng.integers(1, 7, size=5)
rng = np.random.default_rng(seed=42)
second = rng.integers(1, 7, size=5)
print((first == second).all())
```

Output:

```text
True
```

A **seed** makes random numbers repeatable, so that others can check your work.

## Don't panic at long tracebacks

```python error
import numpy as np

np.array([1, 2, 3]) + np.array([1, 2])
```

Output:

```text
ValueError: operands could not be broadcast together with shapes (3,) (2,)
```

Read the last line: the shapes don't match. Then find the lowest line that mentions **your** code.

> **Coming from R?** `dir(module)` is like `ls("package:stats")`, and `help(f)` is like `?f`.

## Common mistakes

- **Copying code for an old version.** Check the date and your version.
- **Learning every option before starting.** Begin with a real question.

## Practical applications

Everything else in this stage.

## Exercises

**Level 1**

1. Which function lists what's inside a module?
2. What are the usual nicknames for NumPy and pandas?

**Level 2**

3. Use `dir` to find the functions in `math` whose name contains "log".
4. Find the pandas documentation. Which page would you open to learn what grouping is?

## Challenge

5. Choose a library that isn't in this course. In 15 minutes, find out what problem it solves, what its main object is, and how to do one small thing with it.

## Summary

Check the version, type and shape. Try things small. Use the documentation as a map.

## Further reading

- [Scientific Python Lectures](https://lectures.scientific-python.org/)

[Stage overview](../README.md) | [Next: NumPy →](02-numpy.md)

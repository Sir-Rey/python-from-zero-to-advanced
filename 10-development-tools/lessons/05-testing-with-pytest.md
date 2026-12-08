# Lesson 5: Testing with pytest

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/05-testing-with-pytest.ipynb)

## Learning objectives

- Write and run unit tests.
- Read a failing test.
- Test many cases with one function.

## Introduction

You've used `assert` from Stage 04. **pytest** finds all your tests, runs them, and gives you a clear report when something fails.

## The idea in plain English

Tests are a safety net. You change something on Tuesday, and within seconds you know whether you broke what worked on Monday.

A **unit test** checks one small piece, usually one function.

## Why it matters

A wrong formula in an analysis can end up in a publication. A two-line test could have caught it.

## Set up

**VS Code:** run `python -m pip install pytest` in the terminal. Then open the **Testing** panel (the flask icon), choose **Configure Python Tests** and pick **pytest**. A run button appears beside every test.

**Colab:** pytest may already be there. If not, run `%pip install pytest`.

### The rules

- Test files are named `test_something.py`.
- Test functions are named `test_something`.
- Inside, use plain `assert`.

## Your first tests

Here is a module and its test file. In VS Code, create the two files by hand. This cell makes them for you:

```python
from pathlib import Path

Path("seeds.py").write_text(
    '''
def germination_percent(germinated, planted):
    """Return the germination percentage."""
    if planted <= 0:
        raise ValueError("planted must be above 0")
    return germinated / planted * 100
''',
    encoding="utf-8",
)

Path("test_seeds.py").write_text(
    '''
from seeds import germination_percent


def test_typical_tray():
    assert germination_percent(46, 50) == 92


def test_nothing_germinated():
    assert germination_percent(0, 50) == 0


def test_everything_germinated():
    assert germination_percent(50, 50) == 100
''',
    encoding="utf-8",
)
```

### Run them

In the terminal, type `python -m pytest`. From a notebook, use this helper:

```python continue
import subprocess
import sys


def run_tests(*options):
    """Run pytest and return its report."""
    command = [sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", *options]
    return subprocess.run(command, capture_output=True, text=True).stdout


report = run_tests("test_seeds.py")
print("3 passed" in report)
```

Output:

```text
True
```

Use `print(report)` to see all of it. It looks like this:

```text
...                                                    [100%]
3 passed in 0.01s
```

Each dot is a test that passed.

## A failing test

```python continue
Path("test_broken.py").write_text(
    '''
def mean(values):
    return sum(values) / 2


def test_mean():
    assert mean([3, 6, 9]) == 6
''',
    encoding="utf-8",
)
report = run_tests("test_broken.py")
print("1 failed" in report)
print([line for line in report.splitlines() if line.startswith("E ")][0])
```

Output:

```text
True
E       assert 9.0 == 6
```

The line starting with `E` shows what happened: the function returned 9.0, but the test expected 6. Someone divided by 2 and not by the number of values.

## Arrange, act, assert

Good tests have three parts:

```python exercise
def test_heaviest_plot():
    # Arrange: set up the data
    plots = {"A": 4.2, "B": 5.0}

    # Act: call the function
    result = heaviest(plots)

    # Assert: check the result
    assert result == "B"
```

## More examples

### Decimals

```python continue
Path("test_decimals.py").write_text(
    '''
import pytest


def test_sum_of_decimals():
    assert 0.1 + 0.2 == pytest.approx(0.3)


def test_list_of_decimals():
    assert [0.1 + 0.2, 1 / 3] == pytest.approx([0.3, 0.3333], abs=0.001)
''',
    encoding="utf-8",
)
print("2 passed" in run_tests("test_decimals.py"))
```

Output:

```text
True
```

`pytest.approx` allows for tiny rounding errors.

### Errors

```python continue
Path("test_errors.py").write_text(
    '''
import pytest

from seeds import germination_percent


def test_zero_planted_is_refused():
    with pytest.raises(ValueError, match="above 0"):
        germination_percent(5, 0)
''',
    encoding="utf-8",
)
print("1 passed" in run_tests("test_errors.py"))
```

Output:

```text
True
```

The test passes only if the error is raised and its message contains "above 0".

### Many cases in one test

```python continue
Path("test_many.py").write_text(
    '''
import pytest

from seeds import germination_percent


@pytest.mark.parametrize(
    "germinated, planted, expected",
    [
        (46, 50, 92),
        (0, 50, 0),
        (1, 4, 25),
        (50, 50, 100),
    ],
)
def test_germination(germinated, planted, expected):
    assert germination_percent(germinated, planted) == expected
''',
    encoding="utf-8",
)
print("4 passed" in run_tests("test_many.py"))
```

Output:

```text
True
```

Each row becomes its own test, so a failure tells you exactly which case is wrong.

### Choose which tests to run

```python continue
report = run_tests("test_seeds.py", "-k", "nothing")
print("1 passed" in report, "2 deselected" in report)
```

Output:

```text
True True
```

`-k nothing` runs only the tests with "nothing" in their name.

## What should I test?

1. A **normal** case with an answer you worked out by hand.
2. The **edges**: zero, one item, an empty list, the exact limit.
3. **Bad input**: does it raise the right error?
4. Every **bug** you fix, so that it can't come back.

Don't test Python itself. `sum` works.

> **Coming from R?** pytest is like `testthat`: `assert x == y` is `expect_equal(x, y)`, and `pytest.raises` is `expect_error()`.

## Common mistakes

- **Copying the function's formula into the test.** Both will be wrong together. Work out the answer separately.
- **Names that don't start with `test_`.** pytest silently ignores them.
- **Comparing decimals with `==`.**

## Practical applications

Testing the formulas behind every number in your thesis.

## Exercises

**Level 1**

1. Would pytest find a function called `check_mean`?
2. Why use `pytest.approx`?

**Level 2**

3. Write a module with `to_celsius(fahrenheit)` and at least three tests, including 32 and 212.
4. Rewrite them as one test with `parametrize`.

## Challenge

5. Use **test-driven development**: write the tests for `classify(damage)` first, with edges at 5, 20 and 50. Watch them fail. Then write the function until they pass.

## Summary

Put tests in `test_*.py` files, with plain `assert`. Check normal cases, edges and errors.

## Further reading

- [pytest: Get started](https://docs.pytest.org/en/stable/getting-started.html)
- [VS Code: Python testing](https://code.visualstudio.com/docs/python/testing)

[← Previous](04-clean-code.md) | [Stage overview](../README.md) | [Next: Better tests →](06-better-tests.md)

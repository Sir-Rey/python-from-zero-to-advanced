# Lesson 7: Context managers and advanced exceptions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/07-context-managers.ipynb)

## Learning objectives

- Write your own `with` block in two ways.
- Keep the cause of an error.
- Report several errors together.

## Introduction

`with open(...)` always closes the file. You can give your own code the same guarantee.

## The idea in plain English

A context manager is a responsible lab partner. They set things up before you start and clean up after you leave, even if there was an accident.

## Why it matters

Switching off equipment, restoring settings and removing temporary files must happen **every** time.

## With a class

```python
class Pump:
    """A pump that always switches off."""

    def __enter__(self):
        print("pump on")
        return self

    def __exit__(self, error_type, error, traceback):
        print("pump off")

    def water(self, plot):
        print("watering", plot)


with Pump() as pump:
    pump.water("A1")
    pump.water("A2")
```

Output:

```text
pump on
watering A1
watering A2
pump off
```

**Line by line:** `with` calls `__enter__`, and whatever it returns goes to the name after `as`. When the block ends, `__exit__` runs.

### Even after an error

```python error continue
with Pump() as pump:
    pump.water("A1")
    raise RuntimeError("pipe burst")
```

Output:

```text
pump on
watering A1
pump off
RuntimeError: pipe burst
```

"pump off" is printed before the program stops.

## With a generator (shorter)

```python
from contextlib import contextmanager


@contextmanager
def section(title):
    print(f"--- {title} ---")
    try:
        yield
    finally:
        print("--- end ---")


with section("Results"):
    print("mean: 4.2")
```

Output:

```text
--- Results ---
mean: 4.2
--- end ---
```

Everything before `yield` is the setup, and everything after it is the clean-up. The `try`/`finally` makes sure the clean-up runs after an error too.

## More examples

### A timer

```python
import time
from contextlib import contextmanager


@contextmanager
def timer(label):
    start = time.perf_counter()
    try:
        yield
    finally:
        print(f"{label}: {time.perf_counter() - start:.4f} s")


with timer("sorting"):
    sorted(range(100_000), reverse=True)
```

You'll see a line such as `sorting: 0.0021 s`.

### Change a setting, then put it back

```python
from contextlib import contextmanager

settings = {"decimals": 2}


@contextmanager
def temporary(**changes):
    original = settings.copy()
    settings.update(changes)
    try:
        yield
    finally:
        settings.clear()
        settings.update(original)


with temporary(decimals=5):
    print("inside:", settings)
print("after:", settings)
```

Output:

```text
inside: {'decimals': 5}
after: {'decimals': 2}
```

### A temporary folder

```python
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "scratch.txt"
    path.write_text("temporary", encoding="utf-8")
    print(path.exists())
print(path.exists())
```

Output:

```text
True
False
```

### Ignore one expected error

```python
from contextlib import suppress
from pathlib import Path

with suppress(FileNotFoundError):
    Path("old_results.csv").unlink()
print("Carried on")
```

Output:

```text
Carried on
```

`suppress` is a tidy `try`/`except`/`pass`. Use it only when ignoring the error is truly fine.

### Two at once

```python
from pathlib import Path

Path("in.txt").write_text("rust\n", encoding="utf-8")
with open("in.txt", encoding="utf-8") as source, open("out.txt", "w", encoding="utf-8") as target:
    target.write(source.read().upper())
print(Path("out.txt").read_text(encoding="utf-8"))
```

Output:

```text
RUST
```

## Advanced exceptions

### Keep the original cause

```python
class SettingsError(Exception):
    """The settings can't be used."""


def read_depth(settings):
    try:
        return float(settings["depth"])
    except (KeyError, ValueError) as error:
        raise SettingsError("depth is missing or not a number") from error


try:
    read_depth({"depth": "deep"})
except SettingsError as error:
    print(error)
    print("Cause:", error.__cause__)
```

Output:

```text
depth is missing or not a number
Cause: could not convert string to float: 'deep'
```

### Carry extra information

```python
class ReadingError(Exception):
    """A sensor reading that can't be used."""

    def __init__(self, sensor, value):
        super().__init__(f"{sensor} gave {value}")
        self.sensor = sensor
        self.value = value


try:
    raise ReadingError("T3", 999)
except ReadingError as error:
    print(error)
    print("Check sensor", error.sensor)
```

Output:

```text
T3 gave 999
Check sensor T3
```

### Add a note

```python
try:
    try:
        float("4,2")
    except ValueError as error:
        error.add_note("Tip: use a point, not a comma")
        raise
except ValueError as error:
    print(error)
    print(error.__notes__)
```

Output:

```text
could not convert string to float: '4,2'
['Tip: use a point, not a comma']
```

Notes are shown at the end of the traceback.

### Report several problems together

```python
def check(record):
    problems = []
    if record["height"] <= 0:
        problems.append(ValueError("height must be above 0"))
    if not isinstance(record["name"], str):
        problems.append(TypeError("name must be text"))
    if problems:
        raise ExceptionGroup("invalid record", problems)


try:
    check({"height": -5, "name": 7})
except ExceptionGroup as group:
    for problem in group.exceptions:
        print(type(problem).__name__, "-", problem)
```

Output:

```text
ValueError - height must be above 0
TypeError - name must be text
```

An `ExceptionGroup` (Python 3.11 and later) carries several exceptions at once.

## Common mistakes

- **Leaving out `try`/`finally` around `yield`.** After an error, the clean-up is skipped.
- **Returning `True` from `__exit__`.** That hides the error.

> **Coming from R?** `on.exit()` and the `withr` package do the same job.

## Practical applications

Connections to databases and instruments, temporary files and timing parts of an analysis.

## Exercises

**Level 1**

1. Which method runs at the end of a `with` block?
2. In a `@contextmanager` function, what does `yield` separate?

**Level 2**

3. Write a class `Door` that prints "open" and "closed" around a `with` block.
4. Write the same thing with `@contextmanager`.

## Challenge

5. Write a context manager `safe_write(path)` that writes to a temporary file, and replaces the real file only if no error occurred.

## Summary

Use `with` whenever something must be cleaned up. `@contextmanager` is the quick way to write one. Keep causes with `raise ... from`.

## Further reading

- [contextlib](https://docs.python.org/3/library/contextlib.html)

[← Previous](06-decorators.md) | [Stage overview](../README.md) | [Next: Type hints and enumerations →](08-type-hints-and-enums.md)

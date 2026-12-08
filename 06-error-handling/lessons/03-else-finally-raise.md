# Lesson 3: else, finally and raise

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/06-error-handling/03-else-finally-raise.ipynb)

## Learning objectives

- Run code only when `try` succeeds, or always.
- Raise an exception when something is wrong.
- Choose between raising and returning `None`.

## Introduction

`try` has two more parts: `else` and `finally`. You can also do the opposite of handling an error: **raise** one, to say clearly that something isn't right.

## The idea in plain English

- `else`: it went well, so continue with the next step.
- `finally`: tidy the bench, whatever happened.
- `raise`: pull the emergency cord.

## Why it matters

A function that accepts nonsense gives nonsense back. Stopping early with a clear message is kinder than a strange result an hour later.

## Syntax

```text
try:
    risky code
except SomeError:
    runs if that error happened
else:
    runs if there was no error
finally:
    always runs
```

## Simple examples

```python
def convert(text):
    try:
        value = float(text)
    except ValueError:
        print("  except: not a number")
    else:
        print("  else: value is", value)
    finally:
        print("  finally: done")


print("Good input")
convert("4.2")
print("Bad input")
convert("abc")
```

Output:

```text
Good input
  else: value is 4.2
  finally: done
Bad input
  except: not a number
  finally: done
```

**Line by line:** with good input, `try`, `else` and `finally` run. With bad input, `except` and `finally` run.

### finally runs even when the error isn't caught

```python error
try:
    print("Pump on")
    print(1 / 0)
finally:
    print("Pump off")
```

Output:

```text
Pump on
Pump off
ZeroDivisionError: division by zero
```

"Pump off" is printed before the program stops. This is what `with` does for files: it guarantees the closing step.

## Raising exceptions

```python error
def germination_percent(germinated, planted):
    """Return the germination percentage."""
    if planted <= 0:
        raise ValueError("planted must be above 0")
    if germinated > planted:
        raise ValueError(f"{germinated} germinated, but only {planted} planted")
    return germinated / planted * 100


print(germination_percent(46, 50))
print(germination_percent(60, 50))
```

Output:

```text
92.0
ValueError: 60 germinated, but only 50 planted
```

The first call works and prints 92.0. The second is impossible in real life, so the function refuses and says why.

## More examples

### Raise in one place, handle in another

```python
def plot_area(length_m, width_m):
    if length_m <= 0 or width_m <= 0:
        raise ValueError(f"sizes must be positive, got {length_m} and {width_m}")
    return length_m * width_m


for size in [(5, 3), (5, -3), (4, 4)]:
    try:
        print(plot_area(*size))
    except ValueError as error:
        print("Skipped:", error)
```

Output:

```text
15
Skipped: sizes must be positive, got 5 and -3
16
```

The function spots the problem. The caller decides what to do about it.

### Raise the right type

```python
def count_bases(sequence):
    if not isinstance(sequence, str):
        raise TypeError("sequence must be text")
    if sequence == "":
        raise ValueError("sequence is empty")
    return len(sequence)


for value in ["ATGC", "", 42]:
    try:
        print(count_bases(value))
    except (TypeError, ValueError) as error:
        print(type(error).__name__, "-", error)
```

Output:

```text
4
ValueError - sequence is empty
TypeError - sequence must be text
```

Use `TypeError` for the wrong kind of value and `ValueError` for an unsuitable one. `type(error).__name__` is the exception's name as text.

### Add context and pass it on

```python error
def parse_yield(text, line_number):
    try:
        return float(text)
    except ValueError as error:
        raise ValueError(f"line {line_number}: {text!r} is not a yield") from error


print(parse_yield("4.2", 1))
print(parse_yield("4,2", 2))
```

Output:

```text
4.2
ValueError: line 2: '4,2' is not a yield
```

`float` alone would not mention the line number. `from error` keeps the original error in the traceback too. `!r` shows the text in quotation marks.

### Look, then pass it on

```python error
try:
    readings = [21, 24]
    print(readings[5])
except IndexError:
    print("Problem while reading the sensor")
    raise
```

Output:

```text
Problem while reading the sensor
IndexError: list index out of range
```

`raise` alone sends the same exception onwards, so you can note a problem without hiding it.

### else keeps try small

```python
from pathlib import Path

Path("height.txt").write_text("158", encoding="utf-8")

try:
    text = Path("height.txt").read_text(encoding="utf-8")
except FileNotFoundError:
    print("No saved height")
else:
    print("Height in metres:", float(text) / 100)
```

Output:

```text
Height in metres: 1.58
```

## Raise, or return None?

| Situation | Choose |
|---|---|
| A missing result is normal (no match found) | Return `None` |
| The input makes no sense, and carrying on would be wrong | Raise |

> **Coming from R?** `raise ValueError("...")` is `stop("...")`. `finally` is the same in `tryCatch()`.

## Common mistakes

- **Vague messages.** "Invalid input" doesn't help. Say what was wrong and what you expected.
- **Using `assert` to check users' input.** Python can be told to skip asserts. Use `raise` for input and `assert` for tests.
- **Putting `return` in `finally`.** It can swallow the error.

## Practical applications

Refusing impossible measurements, and always turning off equipment or closing a connection.

## Exercises

**Level 1**

1. Which blocks run when there is no error: `try`, `except`, `else`, `finally`?
2. What does this print?

```python exercise
try:
    print("A")
except ValueError:
    print("B")
else:
    print("C")
finally:
    print("D")
```

**Level 2**

3. Write `set_ph(value)`, which returns the value if it's from 0 to 14, and otherwise raises a helpful `ValueError`.
4. Call it with `[6.5, 15, -1, 7]` in a loop, printing either the value or the message.

## Challenge

5. Write `mean(values)`, which raises a `TypeError` if any item isn't a number and a `ValueError` if the list is empty. Show that all three situations work.

## Summary

`else` runs on success and `finally` always runs. Raise clear, specific exceptions when input makes no sense.

## Further reading

- [The Python Tutorial: Raising Exceptions](https://docs.python.org/3/tutorial/errors.html#raising-exceptions)

[← Previous](02-try-except.md) | [Stage overview](../README.md) | [Next: Debugging →](04-debugging.md)

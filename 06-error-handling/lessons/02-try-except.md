# Lesson 2: try and except

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/06-error-handling/02-try-except.ipynb)

## Learning objectives

- Handle an expected error without stopping.
- Catch specific exceptions.
- Avoid hiding real bugs.

## Introduction

One bad line in a file of 10,000 shouldn't stop the whole program. With `try` and `except`, you decide what happens when something goes wrong.

## The idea in plain English

"**Try** this. If that particular problem happens, do this instead." It is a safety net under a trapeze: you don't plan to fall, but you're ready if you do.

## Why it matters

People mistype, files go missing and websites go down. Good programs expect it.

## Syntax

```text
try:
    code that might fail
except SomeError:
    what to do if that error happens
```

## Simple examples

```python
try:
    height = float("tall")
    print("Converted")
except ValueError:
    print("That is not a number")
print("Carrying on")
```

Output:

```text
That is not a number
Carrying on
```

**Line by line:** `float("tall")` raises a `ValueError`. Python leaves the `try` block at once, so "Converted" never prints. It runs the matching `except` block, then continues as normal.

When nothing goes wrong, `except` is skipped:

```python
try:
    height = float("158")
    print("Converted")
except ValueError:
    print("That is not a number")
```

Output:

```text
Converted
```

## More examples

### See the message

```python
try:
    int("4.5")
except ValueError as error:
    print("Problem:", error)
```

Output:

```text
Problem: invalid literal for int() with base 10: '4.5'
```

`as error` gives you the exception, so you can show its message.

### Ask until the answer is valid

Here the user typed `ten`, then `10`:

<!-- stdin: ten|10 -->
```python
while True:
    try:
        rows = int(input("Number of rows: "))
        break
    except ValueError:
        print("Please type a whole number, such as 12.")
print(f"{rows} rows")
```

Output (including what the user typed):

```text
Number of rows: ten
Please type a whole number, such as 12.
Number of rows: 10
10 rows
```

`break` is reached only if the conversion worked. This solves the problem left open in Stage 02.

### A safe conversion function

```python
def to_float(text):
    """Return a float, or None if the text isn't a number."""
    try:
        return float(text)
    except ValueError:
        return None


print([to_float(text) for text in ["4.2", "n/a", "", " 5 "]])
```

Output:

```text
[4.2, None, None, 5.0]
```

### Several kinds of error

```python
def divide(a, b):
    try:
        return float(a) / float(b)
    except ValueError:
        return "not a number"
    except ZeroDivisionError:
        return "cannot divide by zero"


print(divide("10", "4"))
print(divide("10", "x"))
print(divide("10", "0"))
```

Output:

```text
2.5
not a number
cannot divide by zero
```

### One response for two errors

```python
record = {"height": "tall"}

for key in ["height", "width"]:
    try:
        print(float(record[key]))
    except (KeyError, ValueError):
        print(f"No usable value for {key}")
```

Output:

```text
No usable value for height
No usable value for width
```

### A missing file

```python
import json


def load_settings(file_name):
    """Return saved settings, or the defaults if there is no file."""
    try:
        with open(file_name, encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return {"min_height": 1, "max_height": 400}


print(load_settings("my_settings.json"))
```

Output:

```text
{'min_height': 1, 'max_height': 400}
```

### Skip bad rows, and report them

```python
lines = ["A,4.2", "B,n/a", "C", "D,5.0"]
yields = {}
problems = []

for number, line in enumerate(lines, start=1):
    try:
        variety, value = line.split(",")
        yields[variety] = float(value)
    except ValueError as error:
        problems.append(f"Line {number} ({line}): {error}")

print(yields)
for problem in problems:
    print(problem)
```

Output:

```text
{'A': 4.2, 'D': 5.0}
Line 2 (B,n/a): could not convert string to float: 'n/a'
Line 3 (C): not enough values to unpack (expected 2, got 1)
```

The good rows are kept, and nothing disappears silently. A wrong number of parts is also a `ValueError`.

> **Coming from R?** This is R's `tryCatch()`, with `except` in place of `error = function(e)`.

## Common mistakes

**Catching everything.** A bare `except:` also hides your own bugs:

```python
values = [1, 2, 3]
try:
    print(sum(valeus) / len(values))
except:
    print("No data")
```

Output:

```text
No data
```

There **is** data. The real problem is the misspelled name `valeus`, and now you'd never know. Always name the exception you expect.

**Too much inside `try`.** Put only the line that might fail in there.

**Doing nothing.** `except ValueError: pass` throws away information. (`pass` means "do nothing".) At least count the problems.

## Practical applications

Reading messy data, checking what users type, and downloading from the internet.

## Exercises

**Level 1**

1. What does this print?

```python exercise
try:
    print("A")
    print([1, 2][9])
    print("B")
except IndexError:
    print("C")
print("D")
```

2. Why is a bare `except:` risky?

**Level 2**

3. Write `safe_get(items, index)`, which returns the item, or `None` if the position doesn't exist.
4. Add up the valid numbers in `["3", "four", "5", ""]`, and count the invalid ones.

## Challenge

5. Write `read_number(prompt, low, high)`, which keeps asking until the user types a number in that range. Use different messages for "not a number" and "out of range".

## Summary

Put the risky line in `try`, and name the exact error in `except`. Never hide a problem silently.

## Further reading

- [The Python Tutorial: Handling Exceptions](https://docs.python.org/3/tutorial/errors.html#handling-exceptions)

[← Previous](01-errors-and-tracebacks.md) | [Stage overview](../README.md) | [Next: else, finally and raise →](03-else-finally-raise.md)

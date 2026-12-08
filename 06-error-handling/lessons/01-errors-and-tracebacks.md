# Lesson 1: Kinds of errors and tracebacks

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/06-error-handling/01-errors-and-tracebacks.ipynb)

## Learning objectives

- Tell syntax, runtime and logical errors apart.
- Recognise common error types.
- Follow a traceback through several functions.

## Introduction

There are three ways a program can go wrong, and each needs a different approach.

## The idea in plain English

Think of a recipe:

- **Syntax error:** a sentence makes no sense. The cook can't even start.
- **Runtime error:** "add 3 eggs", but there are no eggs. The cook stops halfway. In Python this is called an **exception**.
- **Logical error:** it says salt instead of sugar. The cook finishes happily, and the cake is terrible.

## Why it matters

Python reports the first two. Only **you** can notice the third.

## The three kinds

### Syntax error

```python error
heights = [142, 165
print(heights)
```

Output:

```text
SyntaxError: '[' was never closed
```

Nothing runs. Look at the line named in the message, and the line before it.

### Runtime error

```python error
print("Starting")
print(10 / 0)
print("Never reached")
```

Output:

```text
Starting
ZeroDivisionError: division by zero
```

"Starting" was printed before Python stopped.

### Logical error

```python
heights = [140, 150, 160]
mean = sum(heights) / 2
print(mean)
```

Output:

```text
225.0
```

No error, but a mean of 225 is impossible when the tallest plant is 160. **Check results against common sense.** The fix is `len(heights)`.

## More examples: common exceptions

**NameError:** Python doesn't know the name.

```python error
print(plant_height)
```

Output:

```text
NameError: name 'plant_height' is not defined
```

**TypeError:** the wrong type of value for the job.

```python error
print(len(42))
```

Output:

```text
TypeError: object of type 'int' has no len()
```

**ValueError:** the right type, but an unsuitable value.

```python error
print(float("tall"))
```

Output:

```text
ValueError: could not convert string to float: 'tall'
```

**IndexError:** that position doesn't exist.

```python error
readings = [21, 24]
print(readings[2])
```

Output:

```text
IndexError: list index out of range
```

**KeyError:** that key isn't in the dictionary.

```python error
plot = {"variety": "A"}
print(plot["Variety"])
```

Output:

```text
KeyError: 'Variety'
```

Look closely: the capital V makes it a different key.

**AttributeError:** this value has no such method.

```python error
heights = [142, 165]
heights.add(158)
```

Output:

```text
AttributeError: 'list' object has no attribute 'add'
```

Lists use `.append`. Sets use `.add`.

**AttributeError with NoneType:** a very common surprise.

```python error
crops = ["rice", "maize"]
crops = crops.sort()
crops.append("millet")
```

Output:

```text
AttributeError: 'NoneType' object has no attribute 'append'
```

Whenever you see `NoneType`, ask: "Which line gave me `None`?" Here it was `crops = crops.sort()`.

**ModuleNotFoundError:** the module isn't installed, or is misspelled.

```python error
import pandsa
```

Output:

```text
ModuleNotFoundError: No module named 'pandsa'
```

## Following a longer traceback

When functions call functions, the traceback shows the whole chain:

```python error
def mean(values):
    return sum(values) / len(values)


def report(name, values):
    print(f"{name}: {mean(values)}")


report("Block 1", [4, 5])
report("Block 2", [])
```

Output:

```text
Block 1: 4.5
Traceback (most recent call last):
  File "trial.py", line 10, in <module>
    report("Block 2", [])
  File "trial.py", line 6, in report
    print(f"{name}: {mean(values)}")
  File "trial.py", line 2, in mean
    return sum(values) / len(values)
ZeroDivisionError: division by zero
```

(A real traceback may also underline part of a line.)

**Read it from the bottom up:**

1. **What?** Division by zero.
2. **Where did it happen?** Line 2, in `mean`.
3. **Who called it?** Line 6, in `report`.
4. **Who called that?** Line 10, with an empty list. **This is the real cause.**

The place where an error appears isn't always the place to fix it. `mean` is fine, but it was given an empty list.

> If a traceback passes through a library, look for the lowest line that mentions **your own** file. Start there.

> **Coming from R?** `traceback()` in R shows the same chain. Python shows it automatically.

## Common mistakes

- Trusting a result because there was no error.
- Fixing the line where the error appeared without asking how the bad value got there.

## Practical applications

A small test with a known answer catches logical errors before they reach your thesis.

## Exercises

**Level 1**

1. Name the exception: (a) `int("4.5")`, (b) `[1, 2][5]`, (c) `"a" + 1`, (d) `{}["x"]`.
2. Which kind of error does Python **not** report?

**Level 2**

3. This code runs but is wrong. Find the logical error:

```python exercise
temps = [22, 35, 38, 30]
hot_days = 0
for temp in temps:
    if temp > 34:
        hot_days = 1
print(hot_days)
```

4. Write one line of code that causes each of these: `TypeError`, `ValueError`, `AttributeError`.

## Challenge

5. Germination of 46 seeds out of 50 should be 92%. Find the logical error in `46 / 50 + 46 * 100`, and write an `assert` that would have caught it.

## Summary

Python reports syntax and runtime errors, and you must catch logical ones. Read tracebacks from the bottom, then follow the chain up to the cause.

## Further reading

- [Built-in Exceptions](https://docs.python.org/3/library/exceptions.html)

[Stage overview](../README.md) | [Next: try and except →](02-try-except.md)

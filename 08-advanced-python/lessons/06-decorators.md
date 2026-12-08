# Lesson 6: Decorators

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/06-decorators.ipynb)

## Learning objectives

- Explain what `@` does.
- Write a decorator.
- Use ready-made decorators.

## Introduction

You've used `@property`, `@classmethod` and `@dataclass` as recipes. Now you'll see how they work, and write your own.

## The idea in plain English

A decorator is gift wrapping. The present inside is unchanged, but something now happens before and after you reach it.

## Why it matters

Suppose you want to time ten functions. Without decorators, you'd edit all ten. With one, you write the timing once and add a single line above each.

## Build one step by step

### Step 1: a function that wraps a function

```python
def announce(function):
    def wrapper():
        print("before")
        function()
        print("after")

    return wrapper


def water():
    print("watering")


water = announce(water)
water()
```

Output:

```text
before
watering
after
```

`announce` takes a function and returns a new one that does a little extra. Then the name `water` is moved to the new version.

### Step 2: the @ shortcut

```python
def announce(function):
    def wrapper():
        print("before")
        function()
        print("after")

    return wrapper


@announce
def harvest():
    print("harvesting")


harvest()
```

Output:

```text
before
harvesting
after
```

`@announce` means exactly `harvest = announce(harvest)`. There is no other magic.

### Step 3: arguments and return values

```python
from functools import wraps


def show_call(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        result = function(*args, **kwargs)
        print(f"{function.__name__}{args} -> {result}")
        return result

    return wrapper


@show_call
def area(length, width):
    """Return the area."""
    return length * width


total = area(5, 3) + area(2, 2)
print(total)
print(area.__name__, "-", area.__doc__)
```

Output:

```text
area(5, 3) -> 15
area(2, 2) -> 4
19
area - Return the area.
```

**Line by line:** `*args, **kwargs` accept any arguments and pass them on. The wrapper must **return** the result. `@wraps` copies the original name and docstring onto the wrapper, so that `help` still works.

**This is the template for nearly every decorator. Keep it.**

## More examples

### Time a function

```python
import time
from functools import wraps


def timed(function):
    """Print how long a function takes."""

    @wraps(function)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = function(*args, **kwargs)
        seconds = time.perf_counter() - start
        print(f"{function.__name__} took {seconds:.4f} s")
        return result

    return wrapper


@timed
def slow_sum(n):
    return sum(i * i for i in range(n))


answer = slow_sum(100_000)
```

You'll see something like `slow_sum took 0.0061 s`. The number depends on your computer.

### Check the input

```python error
from functools import wraps


def positive_only(function):
    """Refuse arguments that aren't above zero."""

    @wraps(function)
    def wrapper(*args):
        for value in args:
            if value <= 0:
                raise ValueError(f"{function.__name__} needs positive numbers, got {value}")
        return function(*args)

    return wrapper


@positive_only
def area(length, width):
    return length * width


print(area(5, 3))
area(5, -3)
```

Output:

```text
15
ValueError: area needs positive numbers, got -3
```

### A decorator with settings

```python
from functools import wraps


def repeat(times):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for _ in range(times):
                result = function(*args, **kwargs)
            return result

        return wrapper

    return decorator


@repeat(3)
def chirp():
    print("chirp")


chirp()
```

Output:

```text
chirp
chirp
chirp
```

There are three layers: `repeat(3)` returns a decorator, which returns the wrapper.

### Try again after a failure

```python
from functools import wraps

attempts = []


def retry(times):
    """Call the function again if it raises ConnectionError."""

    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            for attempt in range(1, times + 1):
                try:
                    return function(*args, **kwargs)
                except ConnectionError as error:
                    print(f"attempt {attempt} failed: {error}")
                    if attempt == times:
                        raise

        return wrapper

    return decorator


@retry(times=3)
def download():
    attempts.append(1)
    if len(attempts) < 3:
        raise ConnectionError("no signal")
    return "data"


print(download())
```

Output:

```text
attempt 1 failed: no signal
attempt 2 failed: no signal
data
```

This is very useful for web requests (Stage 13).

### Keep a register

```python
ANALYSES = {}


def analysis(function):
    """Add the function to the list of available analyses."""
    ANALYSES[function.__name__] = function
    return function


@analysis
def mean(values):
    return sum(values) / len(values)


@analysis
def spread(values):
    return max(values) - min(values)


for name, function in ANALYSES.items():
    print(name, function([4, 6, 11]))
```

Output:

```text
mean 7.0
spread 7
```

### Two decorators at once

```python
def bold(function):
    return lambda: f"**{function()}**"


def excited(function):
    return lambda: f"{function()}!"


@bold
@excited
def label():
    return "Harvest"


print(label())
```

Output:

```text
**Harvest!**
```

They apply from the bottom up: `excited` first, then `bold`.

## Ready-made: remember results with cache

```python
from functools import cache


@cache
def fibonacci(n):
    print(f"working out {n}")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(4))
print(fibonacci(4))
```

Output:

```text
working out 4
working out 3
working out 2
working out 1
working out 0
3
3
```

Each number is worked out only once. The second call returns the stored answer at once. Use `cache` only on functions that always give the same output for the same input.

## Common mistakes

- **Forgetting to return the result** from the wrapper. The function then gives `None`.
- **Forgetting `return wrapper`.** The decorated name becomes `None`.
- **Leaving out `@wraps`**, which makes error messages and `help` confusing.

> **Coming from R?** There's no `@` in R, but `f <- announce(f)` works in the same way.

## Practical applications

Timing experiments, retrying downloads, storing slow results and checking input.

## Exercises

**Level 1**

1. What does `@timed` above `def f():` mean, written without `@`?
2. In which order do two decorators apply?

**Level 2**

3. Write a decorator `shout` that turns a function's text result into capitals.
4. Write a decorator `count_calls` that prints how many times a function has been called.

## Challenge

5. Write `round_result(decimals)`, a decorator with a setting that rounds the number a function returns.

## Summary

A decorator takes a function and returns a wrapped version. Use the template with `@wraps`, `*args` and `**kwargs`, and return the result.

## Further reading

- [Glossary: decorator](https://docs.python.org/3/glossary.html#term-decorator)
- [functools.cache](https://docs.python.org/3/library/functools.html#functools.cache)

[← Previous](05-closures-and-functional-tools.md) | [Stage overview](../README.md) | [Next: Context managers and advanced exceptions →](07-context-managers.md)

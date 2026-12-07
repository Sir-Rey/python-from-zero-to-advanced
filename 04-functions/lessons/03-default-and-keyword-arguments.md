# Lesson 3: Default and keyword arguments

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/03-default-and-keyword-arguments.ipynb)

## Learning objectives

- Give a parameter a default value.
- Call functions with keyword arguments.
- Avoid the changeable default trap.

## Introduction

You have already used both ideas. In `print("A", "B", sep="-")`, `sep` has a default (a space), and you replaced it by name.

## The idea in plain English

- A **positional argument** is matched by its place in the line.
- A **keyword argument** is matched by name.
- A **default** is the value used if you don't give one, like "with milk, unless you say otherwise".

## Why it matters

What does `seeds_needed(15, 10, 0.8)` mean? Compare `seeds_needed(15, 10, germination=0.8)`. Names make a call explain itself.

## Simple example

```python
def seeds_needed(area_m2, plants_per_m2, germination=0.9):
    return round(area_m2 * plants_per_m2 / germination)


print(seeds_needed(15, 12))
print(seeds_needed(15, 12, 0.5))
print(seeds_needed(15, 12, germination=0.75))
print(seeds_needed(plants_per_m2=12, area_m2=15))
```

Output:

```text
200
360
240
200
```

**Line by line:** the first call uses the default of 0.9. The second replaces it by position, and the third by name. In the last call everything is named, so the order doesn't matter.

## Rules

1. In the definition, parameters with defaults come **last**.
2. In a call, positional arguments come **before** keyword arguments.

```python error
print(round(number=3.14159, 2))
```

Output:

```text
SyntaxError: positional argument follows keyword argument
```

> **Coming from R?** It works as in R, with one difference: R accepts shortened argument names, and Python needs the full name.

## Common mistakes

**A list as a default.** Python creates the default **once**, when it reads the `def`. The same list is then shared by every call:

```python
def add_sample(name, samples=[]):
    samples.append(name)
    return samples


print(add_sample("S1"))
print(add_sample("S2"))
```

Output:

```text
['S1']
['S1', 'S2']
```

The second call should have started with an empty list. The usual fix is to use `None`:

```python
def add_sample(name, samples=None):
    if samples is None:
        samples = []
    samples.append(name)
    return samples


print(add_sample("S1"))
print(add_sample("S2"))
```

Output:

```text
['S1']
['S2']
```

`is None` is the standard way to check for "nothing". The same problem affects dictionaries and sets. Numbers and strings are safe defaults.

## Practical applications

Sensible defaults let beginners use your function simply, while experts can adjust it. Most scientific libraries work this way.

## Exercises

**Level 1**

1. With `def f(a, b=2):`, what are `a` and `b` in `f(5)`? And in `f(b=1, a=9)`?
2. Why is `def f(a=1, b):` not allowed?

**Level 2**

3. Write `make_label(number, prefix="GH", digits=3)` that returns labels such as `GH-007`. Hint: `f"{number:0{digits}d}"`.
4. Call it to make `NG-0007`.

## Challenge

5. Write `summarise(values, decimals=1, show_count=False)`. It returns a string such as `Mean: 4.3`, or `Mean: 4.3 (n=3)` when `show_count` is true.

## Summary

Defaults make arguments optional, and names make calls clear. Never use a list, dictionary or set as a default. Use `None`.

## Further reading

- [The Python Tutorial: Default Argument Values](https://docs.python.org/3/tutorial/controlflow.html#default-argument-values)

[← Previous](02-parameters-and-return.md) | [Stage overview](../README.md) | [Next: \*args and \*\*kwargs →](04-args-and-kwargs.md)

# Lesson 2: Unpacking and advanced comprehensions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/02-unpacking-and-comprehensions.ipynb)

## Learning objectives

- Unpack lists and dictionaries with stars.
- Control how a function must be called.
- Write nested and conditional comprehensions.

## Introduction

You know the basics of unpacking and comprehensions. Here are the forms you'll meet in real code.

## The idea in plain English

Unpacking is opening a parcel and giving each item a name. A star means "and the rest go here".

## Why it matters

A few symbols can replace several lines of indexing, and say more clearly what you mean.

## Unpacking with a star

```python
first, *rest = [142, 165, 158, 171]
print(first, rest)

first, *middle, last = [142, 165, 158, 171]
print(first, middle, last)
```

Output:

```text
142 [165, 158, 171]
142 [165, 158] 171
```

`*rest` always becomes a list, even an empty one.

### Ignore what you don't need

```python
name, _, yield_t_ha = ("A1", "block 2", 4.2)
print(name, yield_t_ha)
```

Output:

```text
A1 4.2
```

`_` tells readers that you don't need that value.

### Unpack nested data

```python
name, (latitude, longitude) = ("North field", (9.4, -0.85))
print(name, longitude)
```

Output:

```text
North field -0.85
```

### Join lists and dictionaries

```python
morning = [21, 24]
afternoon = [30, 29]
print([*morning, *afternoon, 25])

defaults = {"rows": 4, "depth_cm": 3}
chosen = {"rows": 6}
print({**defaults, **chosen})
print(defaults | chosen)
```

Output:

```text
[21, 24, 30, 29, 25]
{'rows': 6, 'depth_cm': 3}
{'rows': 6, 'depth_cm': 3}
```

If a key appears twice, the last one wins. This is a neat way to combine default settings with a user's choices. `|` does the same.

## Functions: controlling how they are called

```python
def plot_heights(heights, *, title="Heights", show_mean=False):
    print(title, heights, show_mean)


plot_heights([142, 165], title="Block 1")
```

Output:

```text
Block 1 [142, 165] False
```

A single `*` means that everything after it **must be named**:

```python error continue
plot_heights([142, 165], "Block 1")
```

Output:

```text
TypeError: plot_heights() takes 1 positional argument but 2 were given
```

This stops mysterious calls like `plot_heights(data, "x", True, False)`.

### Passing arguments through

```python
def area(length, width):
    return length * width


def logged(function, *args, **kwargs):
    print(f"calling {function.__name__} with {args} {kwargs}")
    return function(*args, **kwargs)


print(logged(area, 5, width=3))
```

Output:

```text
calling area with (5,) {'width': 3}
15
```

`logged` collects any arguments and passes them on unchanged. You'll need this pattern for decorators.

## Advanced comprehensions

### Choose between two values

```python
heights = [142, 165, 158]
print(["tall" if height > 150 else "short" for height in heights])
```

Output:

```text
['short', 'tall', 'tall']
```

`A if condition else B` at the **front** picks a value for every item. An `if` at the **end** filters items out. Compare:

```python continue
print([height for height in heights if height > 150])
```

Output:

```text
[165, 158]
```

### Two loops

```python
print([f"{row}{column}" for row in "AB" for column in range(1, 4)])
```

Output:

```text
['A1', 'A2', 'A3', 'B1', 'B2', 'B3']
```

Read the `for` parts from left to right, as if they were nested loops.

### Flatten a list of lists

```python
blocks = [[4.2, 3.9], [5.0], [3.6, 4.4]]
print([value for block in blocks for value in block])
```

Output:

```text
[4.2, 3.9, 5.0, 3.6, 4.4]
```

### Build a grid

```python
print([[row * column for column in range(1, 4)] for row in range(1, 3)])
```

Output:

```text
[[1, 2, 3], [2, 4, 6]]
```

The inner brackets make each row, so you get a list of lists.

### Swap keys and values

```python
codes = {"A": "Alpha", "B": "Beta"}
print({name: code for code, name in codes.items()})
```

Output:

```text
{'Alpha': 'A', 'Beta': 'B'}
```

### Calculate once with the walrus

```python
texts = ["4.2", "n/a", "5.0"]


def to_float(text):
    try:
        return float(text)
    except ValueError:
        return None


print([value for text in texts if (value := to_float(text)) is not None])
```

Output:

```text
[4.2, 5.0]
```

`:=` (nicknamed the **walrus**) gives a value a name in the middle of an expression. Without it, we would call `to_float` twice for every item.

> **Coming from R?** `"tall" if x > 150 else "short"` inside a comprehension is like `ifelse()`.

## Common mistakes

- **Too much in one line.** If there are two loops **and** a condition **and** a calculation, write a normal loop.
- **Mixing up the two kinds of `if`.** To choose, put it at the front, with `else`. To filter, put it at the end, without `else`.

## Practical applications

Merging analysis settings, labelling wells and reshaping data.

## Exercises

**Level 1**

1. After `a, *b = "ATGC"`, what is `b`?
2. What is `{**{"x": 1}, **{"x": 2}}`?

**Level 2**

3. Turn `[3, -1, 4]` into a list in which negative numbers become 0.
4. Make all the two-letter codes from the bases `"ATGC"`. How many are there?

## Challenge

5. Turn a grid on its side (transpose it), so that `[[1, 2, 3], [4, 5, 6]]` becomes `[[1, 4], [2, 5], [3, 6]]`. Try it with a comprehension, then with `zip(*grid)`.

## Summary

Stars collect and spread. An `if`/`else` at the front chooses, and an `if` at the end filters. Keep one-liners readable.

## Further reading

- [The Python Tutorial: Nested List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#nested-list-comprehensions)

[← Previous](01-mutability-and-copying.md) | [Stage overview](../README.md) | [Next: Iterators →](03-iterators.md)

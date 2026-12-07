# Lesson 1: Lists

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/01-lists.ipynb)

## Learning objectives

- Create a list and get items from it.
- Add, change and remove items.
- Avoid the two-names trap.

## Introduction

Storing five plant heights in `height_1` to `height_5` is clumsy, and 500 would be hopeless. A **list** keeps them all under one name.

## The idea in plain English

A list is a row of numbered boxes. You can look in a box, change what's inside, add boxes or remove them. As with strings, numbering starts at 0.

## Why it matters

Lists are the container you will use most. Readings, file names and results nearly always start out as a list.

## Syntax

```text
name = [first, second, third]
```

## Simple examples

```python
heights_cm = [142, 165, 158]
print(heights_cm[0])
print(heights_cm[-1])
print(len(heights_cm))

heights_cm[0] = 145
print(heights_cm)
```

Output:

```text
142
158
3
[145, 165, 158]
```

**Line by line:** square brackets create the list. `[0]` is the first item and `[-1]` the last, just as with strings. `len` counts the items. The assignment replaces the first item, which strings don't allow.

### Adding and removing

```python
crops = ["maize", "rice"]
crops.append("sorghum")
crops.insert(0, "millet")
print(crops)

crops.remove("rice")
last = crops.pop()
print(crops)
print(last)
```

Output:

```text
['millet', 'maize', 'rice', 'sorghum']
['millet', 'maize']
sorghum
```

| Method | What it does |
|---|---|
| `.append(x)` | Adds `x` at the end |
| `.insert(i, x)` | Puts `x` at position `i` |
| `.remove(x)` | Removes the first item equal to `x` |
| `.pop()` | Removes the last item and hands it to you |

An empty list is `[]`. Starting empty and appending inside a loop is very common.

### Is it in there?

```python
crops = ["millet", "maize"]
print("maize" in crops)
print("rice" in crops)
```

Output:

```text
True
False
```

> **Coming from R?** A list is like an R vector that can mix types. One big difference: `[1, 2] * 2` gives `[1, 2, 1, 2]`, not `[2, 4]`. Python lists don't do arithmetic item by item.

## Common mistakes

**Two names, one list.** `=` does not copy a list:

```python
original = [1, 2, 3]
backup = original
original.append(4)
print(backup)

real_backup = original.copy()
original.append(5)
print(real_backup)
```

Output:

```text
[1, 2, 3, 4]
[1, 2, 3, 4]
```

`backup` is a second label on the **same** list, so it changed too. `.copy()` makes a separate list, which stayed at four items.

**Storing the result of `.append()`.** `crops = crops.append("rice")` sets `crops` to `None`, Python's word for "nothing". List methods change the list itself, so write `crops.append("rice")` alone.

**Asking for a missing position:**

```python error
heights_cm = [142, 165, 158]
print(heights_cm[3])
```

Output:

```text
IndexError: list index out of range
```

## Practical applications

```python
valid = []
for reading in [21, -99, 24, 23]:
    if reading != -99:
        valid.append(reading)
print(valid)
```

Output:

```text
[21, 24, 23]
```

The missing value (-99) is left out, and the clean readings are kept for later.

## Exercises

**Level 1**

1. If `x = [5, 6, 7]`, what are `x[1]`, `x[-1]` and `len(x)`?
2. What does this print?

```python exercise
a = ["x"]
b = a
b.append("y")
print(a)
```

**Level 2**

3. Start with an empty list. Use a loop to fill it with the squares of 1 to 5, then print it.
4. From `[12, 0, 15, 0, 9]`, build a new list without the zeros.

## Challenge

5. Using a loop, build a reversed copy of `["a", "b", "c"]`. Hint: `.insert`.

## Summary

Lists hold many values in order, and they can change. Use `.append` to add and `in` to check. Use `.copy()` when you need a separate list.

## Further reading

- [The Python Tutorial: More on Lists](https://docs.python.org/3/tutorial/datastructures.html#more-on-lists)

[Stage overview](../README.md) | [Next: Slicing and looping →](02-slicing-and-looping.md)

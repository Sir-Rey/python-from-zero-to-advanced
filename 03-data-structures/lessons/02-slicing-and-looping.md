# Lesson 2: Slicing and looping through lists

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/02-slicing-and-looping.ipynb)

## Learning objectives

- Take a section of a list.
- Loop with positions using `enumerate`.
- Loop through two lists together using `zip`.

## Introduction

You often need part of a list (the first five readings), an item's position (plot 3 failed), or two lists side by side (names and yields). Python has a neat tool for each.

## The idea in plain English

- A **slice** cuts out a section.
- `enumerate` hands you each item **with its number**.
- `zip` pairs items up, like the two sides of a zip.

## Why it matters

These tools replace fiddly counting code, which is where many mistakes hide.

## Slicing

```python
rain_mm = [0, 12, 5, 0, 30, 8, 0]
print(rain_mm[1:4])
print(rain_mm[:3])
print(rain_mm[-2:])
print(rain_mm[::2])
```

Output:

```text
[12, 5, 0]
[0, 12, 5]
[8, 0]
[0, 5, 30, 0]
```

**Line by line:** `[1:4]` starts at 1 and stops before 4. A missing start means "from the beginning", and a missing end means "to the end". `[-2:]` is the last two. `[::2]` takes every second item. A slice is a new list, so the original is unchanged.

## enumerate

```python
heights_cm = [142, 165, 158]
for number, height in enumerate(heights_cm, start=1):
    print(f"Plant {number}: {height} cm")
```

Output:

```text
Plant 1: 142 cm
Plant 2: 165 cm
Plant 3: 158 cm
```

**Line by line:** each pass supplies two things, so the loop has two names. `start=1` begins the numbering at 1. Without it, numbering starts at 0.

## zip

```python
varieties = ["A", "B", "C"]
yields = [4.2, 3.6, 5.0]
for variety, yield_t_ha in zip(varieties, yields):
    print(f"{variety}: {yield_t_ha}")
```

Output:

```text
A: 4.2
B: 3.6
C: 5.0
```

> **Coming from R?** `enumerate` replaces the `for (i in seq_along(x))` habit. `x[:3]` is like `head(x, 3)`, and `x[-2:]` is like `tail(x, 2)`.

## Common mistakes

**Lists of different lengths.** `zip` stops at the shorter one without telling you:

```python
for pair in zip([1, 2, 3], ["a", "b"]):
    print(pair)
```

Output:

```text
(1, 'a')
(2, 'b')
```

The 3 vanished. Write `zip(x, y, strict=True)` to get an error instead. The round brackets show a tuple, which is the next lesson.

**Removing items from a list while looping through it.** Python loses its place and skips items. Build a new list instead.

## Practical applications

Change from one day to the next, by pairing a list with a shifted copy of itself:

```python
heights_cm = [10, 12, 15, 21]
for before, after in zip(heights_cm, heights_cm[1:]):
    print(after - before)
```

Output:

```text
2
3
6
```

Here the different lengths are useful: four measurements have three gaps between them.

## Exercises

**Level 1**

1. With `x = [10, 20, 30, 40, 50]`, what are `x[1:3]`, `x[:2]` and `x[-1:]`?
2. What is the first number `enumerate(x)` gives?

**Level 2**

3. Print a numbered shopping list, starting from 1, for `["seeds", "gloves", "twine"]`.
4. Given `planted = [50, 40, 60]` and `germinated = [45, 38, 48]`, print each germination percentage with 1 decimal place.

## Challenge

5. With `heights = [10, 12, 15, 21, 23]` measured daily, find which day-to-day gap had the most growth. Print both the gap number (starting at 1) and the growth.

## Summary

Slices leave out the end. Use `enumerate` when you need the position and `zip` when you need two lists together.

## Further reading

- [The Python Tutorial: Looping Techniques](https://docs.python.org/3/tutorial/datastructures.html#looping-techniques)

[← Previous](01-lists.md) | [Stage overview](../README.md) | [Next: Tuples →](03-tuples.md)

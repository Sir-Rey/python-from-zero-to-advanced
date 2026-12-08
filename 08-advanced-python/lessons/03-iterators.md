# Lesson 3: Iterators

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/03-iterators.ipynb)

## Learning objectives

- Explain what a `for` loop does behind the scenes.
- Tell an iterable from an iterator.
- Use tools from `itertools`.

## Introduction

How can `for` work on lists, files, dictionaries and your own classes? They all follow the same simple agreement.

## The idea in plain English

A book is **iterable**: you can read it page by page. A **bookmark** is an **iterator**: it remembers where you are and gives you the next page. One book can have several bookmarks.

## Why it matters

Once you know the agreement, you understand why some things can be looped over only once, which is a common source of confusion.

## Simple examples

### Do it by hand

```python
crops = ["maize", "rice"]
bookmark = iter(crops)
print(next(bookmark))
print(next(bookmark))
```

Output:

```text
maize
rice
```

```python error continue
next(bookmark)
```

Output:

```text
StopIteration
```

`iter()` creates the iterator, and `next()` asks for the next item. When nothing is left, Python raises `StopIteration`.

### What for really does

```python
crops = ["maize", "rice"]
bookmark = iter(crops)
while True:
    try:
        crop = next(bookmark)
    except StopIteration:
        break
    print(crop)
```

Output:

```text
maize
rice
```

This is the same as `for crop in crops: print(crop)`.

### A default instead of an error

```python
readings = iter([21])
print(next(readings, "no more"))
print(next(readings, "no more"))
```

Output:

```text
21
no more
```

### Iterators run out

```python
pairs = zip(["A", "B"], [4.2, 3.6])
print(list(pairs))
print(list(pairs))
```

Output:

```text
[('A', 4.2), ('B', 3.6)]
[]
```

`zip`, `map`, `filter`, `enumerate` and files are all iterators, so they work **once**. If you need the data twice, store it with `list(...)`.

## More examples

### Find the first match

```python
heights = [142, 139, 165, 171]
print(next(height for height in heights if height > 150))
print(next((height for height in heights if height > 200), None))
```

Output:

```text
165
None
```

Python stops as soon as it finds one.

### Skip a header line

```python
from pathlib import Path

Path("data.txt").write_text("height\n142\n165\n", encoding="utf-8")
with open("data.txt", encoding="utf-8") as file:
    next(file)
    print([int(line) for line in file])
```

Output:

```text
[142, 165]
```

### Your own iterator

```python
class Countdown:
    """Count down from a number to 1."""

    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


print(list(Countdown(3)))
print(sum(Countdown(4)))
```

Output:

```text
[3, 2, 1]
10
```

`__iter__` and `__next__` are the whole agreement. The next lesson shows a much shorter way to write this.

## itertools

The standard library has a toolbox for looping.

### Every combination

```python
from itertools import combinations, product

print(list(combinations(["A", "B", "C"], 2)))
print(list(product(["A", "B"], ["net", "none"])))
```

Output:

```text
[('A', 'B'), ('A', 'C'), ('B', 'C')]
[('A', 'net'), ('A', 'none'), ('B', 'net'), ('B', 'none')]
```

`combinations` gives every pair to compare. `product` gives every variety with every treatment: a full factorial design.

### Neighbours and groups of a fixed size

```python
from itertools import batched, pairwise

heights = [10, 12, 15, 21]
print([after - before for before, after in pairwise(heights)])
print(list(batched(["S1", "S2", "S3", "S4", "S5"], 2)))
```

Output:

```text
[2, 3, 6]
[('S1', 'S2'), ('S3', 'S4'), ('S5',)]
```

`batched` needs Python 3.12 or later.

### Chain, slice and running totals

```python
from itertools import accumulate, chain, count, islice

print(list(chain([1, 2], [3], [4, 5])))
print(list(islice(count(start=100), 3)))
print(list(accumulate([5, 0, 12, 3])))
```

Output:

```text
[1, 2, 3, 4, 5]
[100, 101, 102]
[5, 5, 17, 20]
```

`count` goes on for ever, so `islice` takes only the first three. `accumulate` gives running totals, such as the rainfall so far this season.

> **Coming from R?** `combinations` is like `combn()`, `product` is like `expand.grid()`, and `accumulate` is like `cumsum()`.

## Common mistakes

- **Using an iterator twice.** The second time, it's empty, and there is no error.
- **Calling `len()` on an iterator.** It doesn't know its length. Use `list()` first.
- **Looping over `count()` without a limit.**

## Practical applications

Comparing every pair of varieties, designing experiments and processing samples in batches.

## Exercises

**Level 1**

1. Which raises `StopIteration`: `iter` or `next`?
2. What does the second line print? `z = zip([1], [2]); list(z)` and then `print(list(z))`

**Level 2**

3. List every pair of four varieties to compare. How many pairs are there?
4. Make a list of all 24 treatment combinations from 3 varieties, 2 kinds of protection and 4 blocks.

## Challenge

5. Write an iterator class `EveryNth(items, n)` that gives every nth item, starting with the first.

## Summary

`for` calls `iter` once and `next` repeatedly. Iterators run out. `itertools` has ready-made patterns.

## Further reading

- [itertools](https://docs.python.org/3/library/itertools.html)

[← Previous](02-unpacking-and-comprehensions.md) | [Stage overview](../README.md) | [Next: Generators →](04-generators.md)

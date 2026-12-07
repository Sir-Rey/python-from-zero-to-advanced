# Lesson 7: Comprehensions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/07-comprehensions.ipynb)

## Learning objectives

- Build a list in one line.
- Filter while building.
- Know when a normal loop is better.

## Introduction

"Make a new list by doing something to each item" is so common that Python has a short form for it: the **comprehension**.

## The idea in plain English

A comprehension is a loop that reads like a sentence: "give me the height in metres **for each** height in the list".

## Why it matters

You will see comprehensions in almost all Python code, so you need to be able to read them.

## From loop to comprehension

```python
heights_cm = [142, 165, 158]

heights_m = []
for height in heights_cm:
    heights_m.append(height / 100)
print(heights_m)

heights_m = [height / 100 for height in heights_cm]
print(heights_m)
```

Output:

```text
[1.42, 1.65, 1.58]
[1.42, 1.65, 1.58]
```

**How to read it:** start in the middle. `for height in heights_cm` is the loop, and `height / 100` is what goes into the new list. The square brackets say "make a list".

## Syntax

```text
[what_to_keep for item in group]
[what_to_keep for item in group if condition]
```

## Filtering

```python
readings = [21, -99, 24, 23]
valid = [reading for reading in readings if reading != -99]
print(valid)
```

Output:

```text
[21, 24, 23]
```

Only items that pass the `if` are kept.

## Dictionary comprehensions

Use curly braces and `key: value`:

```python
yields = {"A": 4.2, "B": 3.6, "C": 5.0}
high = {variety: value for variety, value in yields.items() if value > 4}
print(high)

varieties = ["A", "B"]
plots = [12, 15]
print({variety: count for variety, count in zip(varieties, plots)})
```

Output:

```text
{'A': 4.2, 'C': 5.0}
{'A': 12, 'B': 15}
```

> **Coming from R?** R does this with vectors: `heights / 100` and `readings[readings != -99]`. A list comprehension is closest to `sapply()` combined with a filter.

## Common mistakes

- **Cramming in too much.** If you need to read it twice, use a loop.
- **Using a comprehension just to print.** Comprehensions are for building something. Use a loop for actions.
- **Putting `if` in the wrong place.** To filter, it goes at the **end**.

## Practical applications

```python
files = ["leaf_01.jpg", "notes.txt", "leaf_02.jpg"]
images = [name for name in files if name.endswith(".jpg")]
print(images)
```

Output:

```text
['leaf_01.jpg', 'leaf_02.jpg']
```

`.endswith()` checks how a string ends.

## Exercises

**Level 1**

1. What does `[n * 2 for n in range(4)]` give?
2. Rewrite this as a comprehension:

```python exercise
result = []
for word in ["Maize", "Rice"]:
    result.append(word.lower())
```

**Level 2**

3. From `[18, 25, 31, 22]` (Celsius), make a list in Fahrenheit, rounded to 1 decimal place.
4. From `["S1", "X9", "S2"]`, keep only the codes that start with S. There is a `.startswith()` method.

## Challenge

5. From `"GATTACA"`, build a dictionary of base counts in one line, using `set()` and `.count()`.

## Summary

`[expression for item in group if condition]` builds a list in one line. Keep it simple, or use a loop.

## Further reading

- [The Python Tutorial: List Comprehensions](https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions)

[← Previous](06-nested-structures.md) | [Stage overview](../README.md) | [Next: Sorting and choosing →](08-sorting-and-choosing.md)

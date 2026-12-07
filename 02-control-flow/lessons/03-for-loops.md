# Lesson 3: for loops and range()

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/03-for-loops.ipynb)

## Learning objectives

- Repeat code for each item in a group.
- Use `range()` to count.
- Loop through strings and simple lists.

## Introduction

You could print labels for 100 plots with 100 `print` lines. Or you could write two lines and let Python repeat them.

## The idea in plain English

A `for` loop says: "**for each** thing in this group, do the following." It is like walking along a row of plants and doing the same job at each one.

## Why it matters

Repetition is where computers shine. The same two lines handle 3 plots or 3 million.

## Syntax

```text
for item in group:
    do something with item
```

You choose the name `item`. Python attaches it to the next thing each time round. One pass is called an **iteration**.

## Simple examples

```python
for plot in range(3):
    print(f"Visiting plot {plot}")
print("Done")
```

Output:

```text
Visiting plot 0
Visiting plot 1
Visiting plot 2
Done
```

**Line by line:** `range(3)` supplies 0, 1 and 2: three numbers, starting from 0. The indented line runs once for each. The last line isn't indented, so it runs once, at the end.

### Three forms of range

| Form | Numbers |
|---|---|
| `range(4)` | 0, 1, 2, 3 |
| `range(1, 5)` | 1, 2, 3, 4 |
| `range(0, 10, 3)` | 0, 3, 6, 9 |

The last form is start, stop, step. As with slices, the stop number is **left out**.

### Looping through text and lists

```python
for base in "ATG":
    print(base)

for crop in ["maize", "rice"]:
    print(crop.upper())
```

Output:

```text
A
T
G
MAIZE
RICE
```

A string gives one character at a time. The square brackets make a **list**, a group of values in order. Stage 03 covers lists fully.

### Building a total

```python
total = 0
for height in [120, 135, 150]:
    total += height
    print(f"Added {height}, total is now {total}")
```

Output:

```text
Added 120, total is now 120
Added 135, total is now 255
Added 150, total is now 405
```

`total` starts at 0 **before** the loop. Each pass adds one height. This is called the accumulator pattern, and you will use it constantly.

> **Coming from R?** `for (i in 1:3)` gives 1, 2, 3. `range(3)` gives 0, 1, 2, and `range(1, 4)` gives 1, 2, 3.

## Common mistakes

- **Expecting `range(1, 5)` to include 5.** It stops at 4.
- **Putting `total = 0` inside the loop.** That resets it on every pass.
- **Forgetting to indent.** Python reports `expected an indented block`.

## Practical applications

```python
for plot_number in range(1, 4):
    print(f"GH2026-{plot_number:03d}")
```

Output:

```text
GH2026-001
GH2026-002
GH2026-003
```

Change the 4 to 501, and you have 500 sample labels.

## Exercises

**Level 1**

1. List the numbers from `range(2, 11, 4)`.
2. How many times does `for i in range(5, 5):` run?

**Level 2**

3. Print the 7 times table from 7 x 1 to 7 x 12.
4. Print the average of `[4.1, 3.8, 5.0, 4.5]`, using a loop for the total. `len()` works on lists too.

## Challenge

5. Use a loop and an `if` to count the G and C bases in `"ATGCGCTTAGC"`, without `.count()`.

## Summary

A `for` loop repeats a block once per item. `range` counts and leaves out the stop number. Set up totals before the loop.

## Further reading

- [The Python Tutorial: for Statements](https://docs.python.org/3/tutorial/controlflow.html#for-statements)

[← Previous](02-nested-conditions.md) | [Stage overview](../README.md) | [Next: while loops →](04-while-loops.md)

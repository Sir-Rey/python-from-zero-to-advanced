# Lesson 6: Nested loops and loop patterns

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/02-control-flow/06-nested-loops-and-patterns.ipynb)

## Learning objectives

- Use a loop inside a loop.
- Recognise the count, total and largest-value patterns.

## Introduction

A field has blocks, and each block has plots. To visit every plot, you go through the blocks, and within each block, through its plots. That is a nested loop.

## The idea in plain English

Think of a clock. For each step of the hour hand, the minute hand goes all the way round. The inner loop finishes **completely** for each single step of the outer loop.

## Why it matters

Grids are everywhere in science: field layouts, well plates, and images, which are grids of pixels.

## Simple example

```python
for block in range(1, 3):
    for plot in range(1, 4):
        print(f"Block {block}, plot {plot}")
    print("Block finished")
```

Output:

```text
Block 1, plot 1
Block 1, plot 2
Block 1, plot 3
Block finished
Block 2, plot 1
Block 2, plot 2
Block 2, plot 3
Block finished
```

**Line by line:** `block` becomes 1, and the inner loop runs for plots 1, 2 and 3. "Block finished" is in the outer block only, so it prints once per block. Then `block` becomes 2 and it all repeats: 2 x 3 = 6 visits.

### Drawing a grid

```python
for row in "AB":
    for column in range(1, 5):
        print(f"{row}{column}", end=" ")
    print()
```

Output:

```text
A1 A2 A3 A4
B1 B2 B3 B4
```

`end=" "` keeps the wells on one line. The empty `print()` starts a new line after each row.

## Three patterns worth knowing

```python
heights = [142, 165, 158, 171, 149]

count_tall = 0
total = 0
tallest = heights[0]

for height in heights:
    total += height
    if height > 150:
        count_tall += 1
    if height > tallest:
        tallest = height

print(f"Mean: {total / len(heights)}")
print(f"Above 150 cm: {count_tall}")
print(f"Tallest: {tallest}")
```

Output:

```text
Mean: 157.0
Above 150 cm: 3
Tallest: 171
```

**How each one works**

- **Total:** start at 0, and add every item.
- **Count:** start at 0, and add 1 when a condition is true.
- **Largest:** start with the first item, and replace it whenever you meet a larger one. This is the answer to the "tallest plant" exercise from your very first lesson.

Python has shortcuts, `sum()` and `max()`. It is still worth knowing the patterns, because real problems rarely fit a shortcut exactly.

> **Coming from R?** R users often avoid loops by using vectorised code, such as `mean(x)`. Plain Python lists don't work that way, so loops are normal here. NumPy brings vectorised code in Stage 11.

## Common mistakes

- **Using the same name in both loops.** The inner one overwrites the outer one.
- **Starting "largest" at 0.** If every value is negative, such as winter temperatures, the answer will wrongly be 0.
- **Forgetting how quickly nesting grows.** 1,000 x 1,000 is a million passes.

## Practical applications

Labelling well plates, comparing every sample with every other, and visiting each pixel of an image.

## Exercises

**Level 1**

1. How many times does the inner `print` run if the outer loop is `range(4)` and the inner is `range(5)`?
2. In the grid example, what would happen without the empty `print()`?

**Level 2**

3. Find the **lowest** temperature in `[-2, 4, -7, 1]`.
4. Print a triangle of `#` with 4 rows: one `#` in the first row, four in the last.

## Challenge

5. Print a multiplication table from 1 to 5, with aligned columns.
6. Count how many positions differ between `"GATTACA"` and `"GACTATA"`. This is called the Hamming distance.

## Summary

The inner loop runs fully for each step of the outer loop. Count, total and largest are patterns you will reuse everywhere.

## Further reading

- [The Python Tutorial: More Control Flow Tools](https://docs.python.org/3/tutorial/controlflow.html)

[← Previous](05-break-and-continue.md) | [Stage overview](../README.md) | [Next: Stage 02 assessment →](../assessment.md)

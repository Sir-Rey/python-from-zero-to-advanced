# Lesson 6: Nested data structures

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/06-nested-structures.ipynb)

## Learning objectives

- Store a table as a list of dictionaries.
- Reach values inside nested structures.
- Group records by category.

## Introduction

Real data is rarely a single row of numbers. A trial has many plots, and each plot has a variety, a block and a yield. You can represent this by putting one container inside another.

## The idea in plain English

Think of a filing cabinet. The cabinet is a list, each folder in it is a dictionary, and the papers are the values. To find one, open the containers from the outside in.

## Why it matters

A **list of dictionaries** is the plain-Python version of a spreadsheet: each dictionary is a row, and each key is a column. Data from files and websites often arrives like this.

## Simple example

```python
plots = [
    {"variety": "A", "yield_t_ha": 4.2},
    {"variety": "B", "yield_t_ha": 3.6},
    {"variety": "A", "yield_t_ha": 4.6},
]

print(plots[1])
print(plots[1]["variety"])

for plot in plots:
    print(f"{plot['variety']}: {plot['yield_t_ha']}")
```

Output:

```text
{'variety': 'B', 'yield_t_ha': 3.6}
B
A: 4.2
B: 3.6
A: 4.6
```

**Line by line:** `plots[1]` is the second row, a whole dictionary. Adding `["variety"]` reaches inside it. Read `plots[1]["variety"]` from left to right: open the list, take item 1, then look up the key. In the f-string, single quotation marks are used inside the double ones.

## Grouping records

This is one of the most useful patterns in data work:

```python
plots = [("A", 4.2), ("B", 3.6), ("A", 4.6)]

groups = {}
for variety, value in plots:
    if variety not in groups:
        groups[variety] = []
    groups[variety].append(value)

print(groups)
for variety, values in groups.items():
    print(f"{variety}: {sum(values) / len(values):.2f}")
```

Output:

```text
{'A': [4.2, 4.6], 'B': [3.6]}
A: 4.40
B: 3.60
```

**How it works:** the first time a variety appears, it gets an empty list. Each yield is then added to its variety's list. `sum()` adds up the values in a list.

## A grid as a list of lists

```python
field = [
    [4, 7, 5],
    [6, 8, 3],
]
print(field[1][0])
print(len(field), "rows and", len(field[0]), "columns")
```

Output:

```text
6
2 rows and 3 columns
```

`field[1][0]` means row 1, column 0. Digital images are stored in much the same way, with a number for each pixel.

> **Coming from R?** A list of dictionaries holds rows, while an R data frame holds columns. In Stage 11, pandas gives you a true data frame. The grouping pattern does what `tapply()` or `group_by()` does.

## Common mistakes

- **Misspelling a key in one row.** You get a `KeyError` halfway through a loop. Print the row to see what's wrong.
- **Nesting too deeply.** If you need four pairs of brackets, simplify the structure.
- **Copying with `.copy()`.** It copies only the outer container, and the inner ones are still shared. Stage 08 covers this.

## Practical applications

Trial records, species lists for each site, well plates and images.

## Exercises

**Level 1**

1. With `data = {"site": "North", "readings": [5, 7, 9]}`, how do you get the 7?
2. With `grid = [[1, 2], [3, 4]]`, what is `grid[0][1]`?

**Level 2**

3. Make a list of three dictionaries, each with a student's `name` and `score`. Print the names of those who scored 50 or more.
4. Add `"passed": True` or `"passed": False` to each of those dictionaries, using a loop.

## Challenge

5. For `[("North", "aphid"), ("South", "moth"), ("North", "moth"), ("North", "aphid")]`, print how many **different** species each site has.

## Summary

Use a list of dictionaries for records and a list of lists for grids. Reach inside from the outside in.

## Further reading

- [The Python Tutorial: Data Structures](https://docs.python.org/3/tutorial/datastructures.html)

[← Previous](05-sets.md) | [Stage overview](../README.md) | [Next: Comprehensions →](07-comprehensions.md)

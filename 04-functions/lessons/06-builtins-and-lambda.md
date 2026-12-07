# Lesson 6: Built-in functions and lambda

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/06-builtins-and-lambda.ipynb)

## Learning objectives

- Use Python's most helpful built-in functions.
- Sort by any rule you like with `key`.
- Read and write a simple `lambda`.

## Introduction

You wrote loops to find totals and largest values. Now that you know how they work, you can use Python's ready-made versions.

## The idea in plain English

**Built-in functions** are tools that are always on the bench. A **lambda** is a tiny function without a name, for a job so small that it isn't worth naming.

## Why it matters

Built-ins are shorter, faster and already tested.

## Useful built-ins

```python
heights_cm = [158, 142, 171]
print(sum(heights_cm), min(heights_cm), max(heights_cm))
print(any(height > 170 for height in heights_cm))
print(all(height > 170 for height in heights_cm))
```

Output:

```text
471 142 171
True
False
```

**Line by line:** `sum`, `min` and `max` do what they say. `any` asks whether **at least one** item is true, and `all` whether **every** item is. Inside the brackets is a comprehension without square brackets, which works here.

## Sorting by a rule

`sorted`, `min` and `max` accept a `key`: a function that says **what to compare**.

```python
crops = ["sorghum", "rice", "maize"]
print(sorted(crops, key=len))


def get_yield(plot):
    return plot["yield_t_ha"]


plots = [
    {"variety": "A", "yield_t_ha": 4.2},
    {"variety": "B", "yield_t_ha": 3.6},
    {"variety": "C", "yield_t_ha": 5.0},
]
best = max(plots, key=get_yield)
print(best["variety"])
```

Output:

```text
['rice', 'maize', 'sorghum']
C
```

**Line by line:** `key=len` compares words by length. There are no brackets after `len`, because we are handing over the function itself and not calling it. `get_yield` pulls out the number to compare, and `max` returns the **whole dictionary** with the largest one.

## Lambda

`get_yield` is a lot of typing for something used once. A lambda does it in place:

```text
lambda parameter: what_to_return
```

```python
yields = {"A": 4.2, "B": 3.6, "C": 5.0}
ranked = sorted(yields.items(), key=lambda pair: pair[1], reverse=True)
print(ranked)
```

Output:

```text
[('C', 5.0), ('A', 4.2), ('B', 3.6)]
```

`.items()` gives pairs such as `("A", 4.2)`. The lambda takes a pair and returns its second part, the yield. This is the direct way to sort a dictionary by value, promised in Stage 03.

> **Coming from R?** `lambda x: x + 1` is like `\(x) x + 1` or `function(x) x + 1`.

## Common mistakes

- **Writing `key=len()`.** The brackets call the function too early.
- **Naming a variable `sum`, `max` or `list`.** That hides the built-in. In a notebook it stays hidden until you restart or run `del sum`.
- **Calling `max([])`.** An empty list gives a `ValueError`. Check first, or write `max(values, default=0)`.
- **Long lambdas.** If it isn't short and obvious, use `def`.

## Practical applications

Finding the best plot, sorting files by size, and checking that all samples passed.

## Exercises

**Level 1**

1. What do `any([False, True])` and `all([False, True])` give?
2. What does `(lambda n: n * 3)(4)` give?

**Level 2**

3. Sort `["plot_12", "plot_3", "plot_7"]` by number. Hint: `int(name[5:])`.
4. Find the student with the lowest score in `[("Ama", 71), ("Esi", 64), ("Kofi", 85)]`.

## Challenge

5. Sort `[("maize", 3), ("rice", 5), ("bean", 3)]` by number from high to low, then by name from A to Z. Hint: a key can return a tuple, and a minus sign reverses numbers.

## Summary

Use built-ins instead of writing your own loops. `key` takes a function that says what to compare, and a lambda is a quick way to write one.

## Further reading

- [Built-in functions](https://docs.python.org/3/library/functions.html)
- [Sorting Techniques: Key Functions](https://docs.python.org/3/howto/sorting.html#key-functions)

[← Previous](05-scope.md) | [Stage overview](../README.md) | [Next: Recursion →](07-recursion.md)

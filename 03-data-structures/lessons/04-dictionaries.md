# Lesson 4: Dictionaries

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/04-dictionaries.ipynb)

## Learning objectives

- Store and look up values by name.
- Add, change and remove entries.
- Count things with a dictionary.

## Introduction

In a list, you find things by position. But nobody remembers that variety B is at position 1. A **dictionary** lets you ask for `"B"` directly.

## The idea in plain English

In a paper dictionary, you look up a word and find its meaning. In Python, you look up a **key** and find its **value**. Each key appears only once.

## Why it matters

Dictionaries make code readable: `plot["yield"]` is clearer than `plot[3]`. They also stay fast with millions of entries.

## Syntax

```text
name = {key: value, key: value}
```

## Simple examples

```python
yields = {"A": 4.2, "B": 3.6}
print(yields["B"])

yields["C"] = 5.0
yields["A"] = 4.4
print(yields)

del yields["B"]
print(len(yields))
print("B" in yields)
```

Output:

```text
3.6
{'A': 4.4, 'B': 3.6, 'C': 5.0}
2
False
```

**Line by line:** curly braces create the dictionary. Square brackets with a key look up its value. Assigning to a new key adds it, and assigning to an existing key replaces its value. `del` removes an entry. `in` checks the **keys**.

### Looping

```python
yields = {"A": 4.2, "B": 3.6}
for variety, value in yields.items():
    print(f"{variety}: {value} t/ha")
```

Output:

```text
A: 4.2 t/ha
B: 3.6 t/ha
```

`.items()` supplies each key with its value. Looping over the dictionary itself gives only the keys, and `.values()` gives only the values.

### Missing keys

```python error
yields = {"A": 4.2}
print(yields["Z"])
```

Output:

```text
KeyError: 'Z'
```

`.get` lets you choose an answer for when the key is missing:

```python
yields = {"A": 4.2}
print(yields.get("Z", "no data"))
```

Output:

```text
no data
```

## The counting pattern

```python
counts = {}
for base in "GATTACA":
    counts[base] = counts.get(base, 0) + 1
print(counts)
```

Output:

```text
{'G': 1, 'A': 3, 'T': 2, 'C': 1}
```

**How it works:** for each base, get the count so far (0 if it's new), add 1 and store it. This pattern works for words, species or anything else.

> **Coming from R?** A dictionary is like a named list: `x[["B"]]` becomes `x["B"]`. The counting pattern does the job of `table()`.

## Common mistakes

- **Using `[ ]` for a key that may not exist.** Use `.get()` or check with `in`.
- **Repeating a key.** `{"A": 1, "A": 2}` keeps only the last value, with no warning.
- **Using a list as a key.** Keys must be unchangeable: strings, numbers or tuples.

## Practical applications

Translating codes to names, storing the settings of an analysis, and describing one sample with all its measurements.

## Exercises

**Level 1**

1. With `d = {"x": 1, "y": 2}`, what are `d["y"]`, `d.get("z", 0)` and `"x" in d`?
2. What is the difference between `d["z"]` and `d.get("z")` when `"z"` is missing?

**Level 2**

3. Create a dictionary of three crops and their prices. Raise every price by 10% and print them to 2 decimal places.
4. Count how often each word appears in `"rust blight rust healthy rust"`. Hint: `.split()` turns text into a list of words.

## Challenge

5. Using a dictionary of base pairs (A-T and G-C), print the complement of `"ATGC"`, which is `TACG`.

## Summary

Dictionaries connect keys to values. Use `.items()` to loop and `.get()` for keys that may be missing.

## Further reading

- [The Python Tutorial: Dictionaries](https://docs.python.org/3/tutorial/datastructures.html#dictionaries)

[← Previous](03-tuples.md) | [Stage overview](../README.md) | [Next: Sets →](05-sets.md)

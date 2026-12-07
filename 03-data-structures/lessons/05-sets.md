# Lesson 5: Sets

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/05-sets.ipynb)

## Learning objectives

- Remove duplicates with a set.
- Compare two groups.

## Introduction

Which species did we find at both sites? Which samples were collected but never measured? These are questions about groups, and **sets** answer them in one line.

## The idea in plain English

A set is a bag in which each thing can appear only once. The bag has no order, so there is no "first" item. You ask one question of it: is this in the bag?

## Why it matters

Comparing two lists with nested loops is slow and easy to get wrong. Sets are quick and read almost like English.

## Simple examples

```python
observed = ["aphid", "beetle", "aphid", "moth", "aphid"]
species = set(observed)
print(len(observed))
print(len(species))
print(sorted(species))
```

Output:

```text
5
3
['aphid', 'beetle', 'moth']
```

**Line by line:** `set()` turns the list into a set and drops the repeats. Sets have no fixed order, so we use `sorted()` to get a list in alphabetical order.

### Comparing groups

```python
north = {"aphid", "beetle", "moth"}
south = {"aphid", "thrips"}

print(sorted(north & south))
print(sorted(north | south))
print(sorted(north - south))
```

Output:

```text
['aphid']
['aphid', 'beetle', 'moth', 'thrips']
['beetle', 'moth']
```

| Symbol | Name | Question |
|---|---|---|
| `&` | Intersection | What is in **both**? |
| `\|` | Union | What is in **either**? |
| `-` | Difference | What is in the first but **not** the second? |

To change a set, use `.add(x)` and `.discard(x)`.

> **Coming from R?** These match `unique()`, `intersect()`, `union()` and `setdiff()`.

## Common mistakes

- **Writing `{}` for an empty set.** That makes an empty dictionary. Use `set()`.
- **Relying on the order.** It can differ from one run to the next.
- **Trying `species[0]`.** Sets have no positions, so this gives a `TypeError`.

## Practical applications

```python
collected = {"S1", "S2", "S3", "S4"}
measured = {"S1", "S3"}
missing = collected - measured
print(f"Still to measure: {sorted(missing)}")
```

Output:

```text
Still to measure: ['S2', 'S4']
```

## Exercises

**Level 1**

1. What is `len({1, 1, 2, 2, 3})`?
2. With `a = {1, 2, 3}` and `b = {3, 4}`, what are `a & b` and `a - b`?

**Level 2**

3. Check whether the list `["S1", "S2", "S1"]` contains any duplicates, by comparing two lengths.
4. Two varieties carry the genes `{"g1", "g2", "g5"}` and `{"g2", "g5", "g9"}`. Print the genes they share.

## Challenge

5. Check that the DNA sequence `"ATGXCA"` contains only A, T, G and C, and print any invalid letters.

## Summary

Sets hold each item once, in no order. Use `&`, `|` and `-` to compare groups.

## Further reading

- [The Python Tutorial: Sets](https://docs.python.org/3/tutorial/datastructures.html#sets)

[← Previous](04-dictionaries.md) | [Stage overview](../README.md) | [Next: Nested structures →](06-nested-structures.md)

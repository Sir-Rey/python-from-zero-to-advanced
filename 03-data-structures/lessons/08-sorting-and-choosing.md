# Lesson 8: Sorting, filtering and choosing a structure

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/08-sorting-and-choosing.ipynb)

## Learning objectives

- Sort a list in either direction.
- Keep linked values together while sorting.
- Choose the right data structure.

## Introduction

Once your data is stored, you want answers: which are the top three? Which passed the limit? You also need to decide how to store it in the first place.

## The idea in plain English

Sorting puts things in order. Filtering keeps only some of them. Choosing a structure means asking how you'll use the data: by position, by name, or just "is it there?"

## Why it matters

A good structure makes the next ten lines easy. A poor one makes them painful.

## Sorting

```python
heights_cm = [165, 142, 158]
print(sorted(heights_cm))
print(sorted(heights_cm, reverse=True))
print(heights_cm)

heights_cm.sort()
print(heights_cm)
```

Output:

```text
[142, 158, 165]
[165, 158, 142]
[165, 142, 158]
[142, 158, 165]
```

**Line by line:** `sorted()` gives a **new** list. `reverse=True` puts the largest first. The third line shows that the original is unchanged. `.sort()` changes the list itself.

### Keeping linked values together

If you sort the yields alone, you lose track of which variety each belongs to. Sort pairs instead:

```python
yields = {"A": 4.2, "B": 3.6, "C": 5.0}
pairs = [(value, variety) for variety, value in yields.items()]
for value, variety in sorted(pairs, reverse=True):
    print(variety, value)
```

Output:

```text
C 5.0
A 4.2
B 3.6
```

Tuples are sorted by their first item, so we put the yield first. If two yields tie, the second item decides. Stage 04 shows a more direct way.

### Top two above a limit

```python
heights_cm = [165, 142, 158, 171]
tall = [height for height in heights_cm if height > 150]
print(sorted(tall, reverse=True)[:2])
```

Output:

```text
[171, 165]
```

Filter, sort, then slice: three small steps that you can read in order.

## Choosing a structure

| Ask yourself | Choose | Example |
|---|---|---|
| Many similar items, in order? | **List** | Daily temperatures |
| A few fixed values that belong together? | **Tuple** | (latitude, longitude) |
| Look things up by name? | **Dictionary** | Yield of each variety |
| No duplicates, or comparing groups? | **Set** | Species at each site |
| A table? | **List of dictionaries** | Trial records |

There is also a difference in speed. To check `x in my_list`, Python looks at items one by one. With a set or dictionary, it goes almost straight to the answer. You won't notice with 100 items, but you will with a million.

> **Coming from R?** `sorted(x)` is `sort(x)`, and sorting pairs does the job of `order()`.

## Common mistakes

- **Writing `x = x.sort()`.** That sets `x` to `None`. Use `x.sort()` or `x = sorted(x)`.
- **Sorting numbers stored as text.** `sorted(["10", "9"])` gives `['10', '9']`, because text is compared one character at a time. Convert to numbers first.
- **Mixing text and numbers.** Python can't order them, and gives a `TypeError`.

## Practical applications

Ranking varieties, finding the hottest days, and listing the samples that failed a quality check.

## Exercises

**Level 1**

1. What is the difference between `sorted(x)` and `x.sort()`?
2. Which structure suits: (a) the GPS position of a field, (b) the price of each crop, (c) the different diseases seen this year, (d) hourly temperatures?

**Level 2**

3. Print the three smallest values in `[9, 4, 7, 1, 8]`.
4. Sort the students in `{"Ama": 71, "Kofi": 85, "Esi": 64}` from highest to lowest score.

## Challenge

5. Find the median of `[7, 3, 9, 1, 5]`, then make your code work for `[7, 3, 9, 1]` too. With an even number of values, the median is the average of the middle two.

## Summary

`sorted()` makes a new list, and `.sort()` changes the old one. Choose a structure by how you will use the data.

## Further reading

- [Python: Sorting Techniques](https://docs.python.org/3/howto/sorting.html)

[← Previous](07-comprehensions.md) | [Stage overview](../README.md) | [Next: Stage 03 assessment →](../assessment.md)

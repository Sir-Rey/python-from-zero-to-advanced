# Lesson 2: Searching

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/02-searching.ipynb)

## Learning objectives

- Write a linear search and a binary search.
- Explain why binary search needs sorted data.
- Use Python's `bisect` module.

## Introduction

In the guessing game you may have noticed that always guessing the middle wins within 7 tries. That's a famous algorithm.

## The idea in plain English

- **Linear search:** look at each item in turn, like checking every pocket for your keys.
- **Binary search:** open a **sorted** book in the middle, decide which half to keep, and repeat.

## Why it matters

Searching is one of the most common things computers do.

## Linear search: O(n)

```python
def linear_search(values, target):
    """Return the position of the target, or None."""
    for position, value in enumerate(values):
        if value == target:
            return position
    return None


heights = [158, 142, 171, 165]
print(linear_search(heights, 171))
print(linear_search(heights, 200))
```

Output:

```text
2
None
```

It works on any list, sorted or not.

## Binary search: O(log n)

We keep two markers, `low` and `high`, around the part that could still contain the target.

```python
def binary_search(values, target):
    """Return the position of the target in a sorted list, or None."""
    low = 0
    high = len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return middle
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return None


ordered = [142, 151, 158, 165, 171, 180]
print(binary_search(ordered, 165))
print(binary_search(ordered, 160))
```

Output:

```text
3
None
```

**Line by line:** look at the middle item. If it's too small, the target must be to the right, so `low` moves past the middle. If it's too big, `high` moves before the middle. When the markers cross, the target isn't there.

### Watch it work

```python
def show_search(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        print(f"{values[low : high + 1]} middle is {values[middle]}")
        if values[middle] == target:
            return
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1


show_search([3, 8, 12, 20, 31, 45, 60], 45)
```

Output:

```text
[3, 8, 12, 20, 31, 45, 60] middle is 20
[31, 45, 60] middle is 45
```

### Compare the steps

```python
def steps_linear(n, target):
    return target + 1


def steps_binary(n, target):
    low, high, steps = 0, n - 1, 0
    while low <= high:
        steps += 1
        middle = (low + high) // 2
        if middle == target:
            return steps
        if middle < target:
            low = middle + 1
        else:
            high = middle - 1


for n in [100, 10_000, 1_000_000]:
    print(f"{n:>9,}: linear {steps_linear(n, n - 1):>9,}  binary {steps_binary(n, n - 1)}")
```

Output:

```text
      100: linear       100  binary 7
   10,000: linear    10,000  binary 14
1,000,000: linear 1,000,000  binary 20
```

### It fails on unsorted data

```python continue
def found(values, target):
    low, high = 0, len(values) - 1
    while low <= high:
        middle = (low + high) // 2
        if values[middle] == target:
            return True
        if values[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return False


messy = [9, 2, 7, 1, 5]
print(found(messy, 9), found(sorted(messy), 9))
```

Output:

```text
False True
```

The 9 is there, but binary search threw away the half that contained it. No error, just a wrong answer.

## More examples

### With recursion

```python
def search(values, target, low, high):
    if low > high:
        return None
    middle = (low + high) // 2
    if values[middle] == target:
        return middle
    if values[middle] < target:
        return search(values, target, middle + 1, high)
    return search(values, target, low, middle - 1)


ordered = [142, 151, 158, 165, 171]
print(search(ordered, 151, 0, len(ordered) - 1))
```

Output:

```text
1
```

### Python's version: bisect

```python
from bisect import bisect_left, insort

ordered = [142, 151, 158, 165]
print(bisect_left(ordered, 155))
insort(ordered, 155)
print(ordered)
```

Output:

```text
2
[142, 151, 155, 158, 165]
```

`bisect_left` tells you where a value belongs. `insort` puts it there and keeps the list sorted.

### Sort values into classes

```python
from bisect import bisect_right

limits = [5, 20, 50]
labels = ["none", "low", "medium", "high"]
for damage in [2, 5, 30, 80]:
    print(damage, labels[bisect_right(limits, damage)])
```

Output:

```text
2 none
5 low
30 medium
80 high
```

This replaces a chain of `elif` statements.

### Binary search for an answer

You can search through possible **answers**, not just lists. What is the square root of 30?

```python
low, high = 0.0, 30.0
for _ in range(40):
    middle = (low + high) / 2
    if middle**2 < 30:
        low = middle
    else:
        high = middle
print(round(low, 6), round(30**0.5, 6))
```

Output:

```text
5.477226 5.477226
```

## Which should I use?

| Situation | Choose |
|---|---|
| Small list, or a single search | `x in my_list` |
| Many searches for exact values | A set or dictionary |
| Sorted data, or "nearest" questions | `bisect` |

## Common mistakes

- **Forgetting to sort.**
- **Off-by-one errors.** It is `low <= high`, and `middle + 1`, not `middle`. Otherwise the loop may never end.
- **Sorting just to search once.** Sorting costs more than one linear search.

## Practical applications

Finding the weather record nearest to a photo's timestamp, or grading damage into classes.

## Exercises

**Level 1**

1. About how many steps does binary search need for 1,000 items?
2. What must be true of a list before you use binary search?

**Level 2**

3. Write `linear_search_all`, which returns **every** position of a value.
4. Use `bisect` to grade the scores 45, 60, 79 and 80 with the limits 50, 60, 70 and 80 (F, D, C, B, A).

## Challenge

5. Write `nearest(ordered, target)`, which returns the value in a sorted list that is closest to the target. Use `bisect_left`.

## Summary

Linear search works anywhere in O(n). Binary search needs sorted data and takes O(log n).

## Further reading

- [bisect](https://docs.python.org/3/library/bisect.html)

[← Previous](01-big-o.md) | [Stage overview](../README.md) | [Next: Simple sorting →](03-simple-sorting.md)

# Lesson 9: Problem-solving patterns

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/09-problem-solving.ipynb)

## Learning objectives

- Recognise five common patterns.
- Use memory to avoid repeated work.
- Approach an unfamiliar problem calmly.

## Introduction

Many new problems are old problems in disguise. Once you know a few patterns, you often see the solution quickly.

## The idea in plain English

A chess player doesn't calculate every move. They recognise positions they've seen before. Patterns do the same for programmers.

## Why it matters

A pattern can turn a slow, complicated program into a short, fast one.

## Pattern 1: two pointers

Start at both ends and move inwards.

```python
def is_palindrome(text):
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True


print(is_palindrome("level"), is_palindrome("maize"))
```

Output:

```text
True False
```

### Two values with a given sum, in a sorted list

```python
def pair_with_sum(ordered, target):
    left, right = 0, len(ordered) - 1
    while left < right:
        total = ordered[left] + ordered[right]
        if total == target:
            return ordered[left], ordered[right]
        if total < target:
            left += 1
        else:
            right -= 1
    return None


print(pair_with_sum([2, 5, 8, 12, 20], 17))
```

Output:

```text
(5, 12)
```

If the total is too small, only moving `left` can help. One pass replaces a double loop.

## Pattern 2: sliding window

Move a window along the data, and update the answer without starting again.

```python
def wettest_period(rain, days):
    """Return the largest total rain over a number of days in a row."""
    total = sum(rain[:days])
    best = total
    for i in range(days, len(rain)):
        total += rain[i] - rain[i - days]
        best = max(best, total)
    return best


print(wettest_period([0, 12, 5, 0, 30, 8, 0], 3))
```

Output:

```text
38
```

At each step, add the day that enters the window and subtract the one that leaves it.

### GC content along a sequence

```python
def gc_windows(sequence, size):
    """Yield the GC count of every window."""
    count = sum(base in "GC" for base in sequence[:size])
    yield count
    for i in range(size, len(sequence)):
        count += (sequence[i] in "GC") - (sequence[i - size] in "GC")
        yield count


print(list(gc_windows("ATGCGCAT", 4)))
```

Output:

```text
[2, 3, 4, 3, 2]
```

## Pattern 3: remember with a dictionary

```python
def two_sum(values, target):
    """Return the positions of two values that add up to the target."""
    seen = {}
    for position, value in enumerate(values):
        if target - value in seen:
            return seen[target - value], position
        seen[value] = position
    return None


print(two_sum([4, 11, 7, 2], 9))
```

Output:

```text
(2, 3)
```

## Pattern 4: running totals

```python
rain = [0, 12, 5, 0, 30, 8, 0]
totals = [0]
for value in rain:
    totals.append(totals[-1] + value)
print(totals)
print("Days 2 to 5:", totals[5] - totals[1])
```

Output:

```text
[0, 0, 12, 17, 17, 47, 55, 55]
Days 2 to 5: 47
```

Build the totals once. After that, the sum of **any** period takes a single subtraction.

## Pattern 5: dynamic programming

Some recursive functions solve the same small problem again and again:

```python
calls = 0


def fibonacci(n):
    global calls
    calls += 1
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(20), "after", calls, "calls")
```

Output:

```text
6765 after 21891 calls
```

(We use `global` only to count the calls for this demonstration.) Remember each answer, and the work collapses:

```python
from functools import cache


@cache
def fibonacci(n):
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(20), fibonacci(90))
```

Output:

```text
6765 2880067194370816120
```

Storing answers to smaller problems is called **dynamic programming**.

### The fewest bags

Seed comes in bags of 1, 5 and 12 kg. What is the smallest number of bags for 15 kg?

```python
def fewest_bags(target, sizes):
    best = [0] + [None] * target
    for kg in range(1, target + 1):
        options = [best[kg - size] for size in sizes if size <= kg and best[kg - size] is not None]
        if options:
            best[kg] = min(options) + 1
    return best[target]


print(fewest_bags(15, [1, 5, 12]))
```

Output:

```text
3
```

Always taking the largest bag first gives 12 + 1 + 1 + 1, which is 4 bags. The best answer is 5 + 5 + 5. A method that always grabs the best-looking next step is called **greedy**. It is fast, but not always right.

### How different are two sequences?

The **edit distance** is the smallest number of changes, insertions or deletions that turns one text into another.

```python
def edit_distance(first, second):
    previous = list(range(len(second) + 1))
    for i, a in enumerate(first, start=1):
        current = [i]
        for j, b in enumerate(second, start=1):
            change = previous[j - 1] + (a != b)
            current.append(min(previous[j] + 1, current[j - 1] + 1, change))
        previous = current
    return previous[-1]


print(edit_distance("GATTACA", "GCATACA"))
print(edit_distance("sorghum", "sorgum"))
```

Output:

```text
2
1
```

It builds a table in which each cell uses three neighbours that are already solved. DNA alignment programs work on the same principle.

### Suggest a correction

```python continue
known = ["sorghum", "maize", "millet", "rice"]
for typed in ["sorgum", "mazie"]:
    print(typed, "->", min(known, key=lambda crop: edit_distance(typed, crop)))
```

Output:

```text
sorgum -> sorghum
mazie -> maize
```

## A checklist for new problems

1. What goes in, and what comes out? Write two examples by hand.
2. What's the simplest solution that works, even if it's slow? Write it first.
3. Where is work being repeated? Could a set, dictionary or running total remember it?
4. Would sorting the data first help?
5. Can a smaller version of the problem help with the bigger one?
6. Test the fast version against the slow one on random data.

## Common mistakes

- **Starting with the clever solution.** A slow, correct version is valuable: you can test against it.
- **Trusting a greedy method without checking.**

## Practical applications

Scanning genomes, smoothing sensor data, correcting typed names and planning purchases.

## Exercises

**Level 1**

1. Which pattern suits "the hottest 7 days in a row"?
2. Why does `@cache` make `fibonacci` fast?

**Level 2**

3. Find the length of the longest run of dry days (0 mm) in `[0, 0, 5, 0, 0, 0, 2]`.
4. Using running totals, write a function that returns the rain between any two days.

## Challenge

5. Find the length of the longest stretch of a DNA sequence in which no base is repeated. For `"ATGCATG"` it is 4. Use a sliding window and a dictionary or set.

## Summary

Two pointers, sliding windows, dictionaries, running totals and dynamic programming solve a surprising number of problems.

## Further reading

- [Rosalind](https://rosalind.info/) (bioinformatics problems)
- [Exercism Python track](https://exercism.org/tracks/python)

[← Previous](08-trees.md) | [Stage overview](../README.md) | [Next: Stage 09 assessment →](../assessment.md)

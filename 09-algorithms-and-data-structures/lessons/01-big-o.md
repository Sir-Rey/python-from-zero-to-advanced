# Lesson 1: Algorithmic thinking and Big O

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/01-big-o.ipynb)

## Learning objectives

- Break a problem into exact steps.
- Describe how the work grows with the size of the data.
- Recognise common growth rates in code.

## Introduction

Your script handles 100 images in a second. Will 10,000 images take 100 seconds, or three hours? It depends on the algorithm, and you can work it out without running anything.

## The idea in plain English

To find a name in a phone book, you could read every page, or open it in the middle and keep halving. With 10 names, the difference is nothing. With a million, it is a million steps against 20.

**Big O notation** describes how the work grows as the data grows. We write n for the number of items.

| Notation | Name | If n is 10 times bigger, the work is | Example |
|---|---|---|---|
| O(1) | Constant | The same | Look up a dictionary key |
| O(log n) | Logarithmic | A few steps more | Halving a phone book |
| O(n) | Linear | 10 times more | Read every item once |
| O(n log n) | | A bit over 10 times more | Good sorting |
| O(n²) | Quadratic | 100 times more | Compare every pair |
| O(2ⁿ) | Exponential | Hopeless | Try every combination |

## Why it matters

A faster computer may be twice as fast. A better algorithm can be a million times faster.

## Count the steps

### O(n): one loop

```python
def find_largest(values):
    steps = 0
    largest = values[0]
    for value in values:
        steps += 1
        if value > largest:
            largest = value
    return steps


for n in [10, 100, 1000]:
    print(n, find_largest(list(range(n))))
```

Output:

```text
10 10
100 100
1000 1000
```

### O(1): no loop

```python
def first_item(values):
    return values[0]


print(first_item([7, 8, 9]), first_item(list(range(1_000_000))))
```

Output:

```text
7 0
```

The length of the list makes no difference.

### O(n²): a loop in a loop

```python
def count_comparisons(n):
    steps = 0
    for i in range(n):
        for j in range(n):
            steps += 1
    return steps


for n in [10, 100, 1000]:
    print(n, count_comparisons(n))
```

Output:

```text
10 100
100 10000
1000 1000000
```

### O(log n): halving

```python
def count_halvings(n):
    steps = 0
    while n > 1:
        n //= 2
        steps += 1
    return steps


for n in [10, 1000, 1_000_000, 1_000_000_000]:
    print(n, count_halvings(n))
```

Output:

```text
10 3
1000 9
1000000 19
1000000000 29
```

A billion items need only 29 steps. That is the power of halving.

### O(2ⁿ): doubling

```python
def count_subsets(n):
    return 2**n


for n in [5, 10, 20, 50]:
    print(n, count_subsets(n))
```

Output:

```text
5 32
10 1024
20 1048576
50 1125899906842624
```

Adding one item doubles the work. Testing every possible combination of 50 genes is impossible.

## More examples: the same job, two ways

### Slow: check every pair

```python
def has_duplicate_slow(values):
    steps = 0
    for i in range(len(values)):
        for j in range(i + 1, len(values)):
            steps += 1
            if values[i] == values[j]:
                return True, steps
    return False, steps


print(has_duplicate_slow(list(range(1000))))
```

Output:

```text
(False, 499500)
```

### Fast: remember what you've seen

```python
def has_duplicate_fast(values):
    seen = set()
    steps = 0
    for value in values:
        steps += 1
        if value in seen:
            return True, steps
        seen.add(value)
    return False, steps


print(has_duplicate_fast(list(range(1000))))
```

Output:

```text
(False, 1000)
```

Half a million steps against a thousand. The price is extra memory for the set. Trading memory for speed is one of the most useful tricks in programming.

### A hidden loop

```python
samples = [f"S{n}" for n in range(1000)]
wanted = samples[::2]

found_slow = [name for name in wanted if name in samples]
sample_set = set(samples)
found_fast = [name for name in wanted if name in sample_set]
print(len(found_slow), len(found_fast))
```

Output:

```text
500 500
```

They give the same answer, but `name in samples` secretly loops through the **list** each time, so the first is O(n²). With a set it is O(n).

### Measure it

```python
import timeit

setup = "data = list(range(10_000)); data_set = set(data)"
slow = timeit.timeit("9_999 in data", setup, number=1000)
fast = timeit.timeit("9_999 in data_set", setup, number=1000)
print(f"list: {slow:.5f} s, set: {fast:.5f} s")
```

The exact numbers depend on your computer, but the set is usually hundreds of times faster or more. Always **measure** before you spend time on speeding something up.

## The rules

1. **Keep the biggest part.** n² + n becomes O(n²), because for large n the rest hardly matters.
2. **Drop constants.** 3n becomes O(n). Big O is about growth, not exact seconds.
3. **Think of the worst case**, unless you say otherwise.

**Space complexity** uses the same notation for memory. `has_duplicate_slow` needs O(1) extra memory, and the fast version needs O(n).

## Algorithmic thinking

Before you write code for a new problem:

1. Say the problem in your own words. What goes in, and what comes out?
2. Solve a tiny example by hand, and notice what you did.
3. Write the steps in plain English.
4. Turn them into code.
5. Test normal cases and edge cases.
6. Ask whether it is fast enough for the real data.

## Common mistakes

- **Speeding up code that's already fast enough.** Clear code comes first.
- **Ignoring hidden loops**, such as `in` on a list, `.count()`, `.insert(0, x)` and slicing.

> **Coming from R?** Growing a vector with `c(x, new)` in a loop copies it every time, which is O(n²). Python's `.append` doesn't have that problem.

## Practical applications

Deciding whether comparing every pair of 50,000 sequences is realistic. (It is 1.25 billion comparisons.)

## Exercises

**Level 1**

1. What is the Big O of one loop that contains a dictionary lookup?
2. An O(n²) program takes 1 second for 1,000 items. Roughly how long will it take for 10,000?

**Level 2**

3. Give the Big O of this code, and rewrite it to be O(n):

```python exercise
words = ["rust", "blight", "rust"]
counts = {}
for word in words:
    counts[word] = words.count(word)
```

4. Write a function that finds the values two lists have in common, in O(n).

## Challenge

5. Given a list of numbers and a target, find two numbers that add up to the target. Solve it first in O(n²), then in O(n) with a set.

## Summary

Big O describes growth. Watch out for loops inside loops, including hidden ones. Sets and dictionaries often turn O(n²) into O(n).

## Further reading

- [Python wiki: Time complexity](https://wiki.python.org/moin/TimeComplexity)

[Stage overview](../README.md) | [Next: Searching →](02-searching.md)

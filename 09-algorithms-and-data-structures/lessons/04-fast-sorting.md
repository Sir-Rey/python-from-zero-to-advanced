# Lesson 4: Fast sorting

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/04-fast-sorting.ipynb)

## Learning objectives

- Explain "divide and conquer".
- Write merge sort and quicksort.

## Introduction

Sorting a million items with bubble sort needs about 500 billion comparisons. Merge sort needs about 20 million. The trick is to divide the work.

## The idea in plain English

You have 200 exam papers to put in order. Split them between two friends, who each split theirs between two more, until everyone has one paper. One paper is already sorted! Then pairs of friends **merge** their sorted piles, which is easy: just compare the top two papers each time.

This approach is called **divide and conquer**.

## Why it matters

It turns O(n²) into O(n log n), and the same idea solves many other problems.

## Merge sort

### Step 1: merge two sorted lists

```python
def merge(left, right):
    """Combine two sorted lists into one."""
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:]


print(merge([2, 5, 8], [1, 6, 9, 12]))
```

Output:

```text
[1, 2, 5, 6, 8, 9, 12]
```

**Line by line:** `i` and `j` mark the top of each pile. Take the smaller item and move that marker on. When one pile is empty, add whatever is left of the other.

### Step 2: split until it's trivial

```python continue
def merge_sort(values):
    """Return a sorted copy."""
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    return merge(merge_sort(values[:middle]), merge_sort(values[middle:]))


print(merge_sort([5, 2, 9, 1, 7]))
```

Output:

```text
[1, 2, 5, 7, 9]
```

The base case is a list with 0 or 1 items, which is already sorted.

### Watch it

```python continue
def show_merge_sort(values, depth=0):
    if len(values) <= 1:
        return values
    middle = len(values) // 2
    left = show_merge_sort(values[:middle], depth + 1)
    right = show_merge_sort(values[middle:], depth + 1)
    merged = merge(left, right)
    print(f"{'  ' * depth}{left} + {right} -> {merged}")
    return merged


show_merge_sort([5, 2, 9, 1])
```

Output:

```text
  [5] + [2] -> [2, 5]
  [9] + [1] -> [1, 9]
[2, 5] + [1, 9] -> [1, 2, 5, 9]
```

**Why O(n log n)?** You can halve n items about log n times, and each level merges all n items once.

## Quicksort

Pick one item, the **pivot**. Put smaller items on its left and larger ones on its right. Then sort each side in the same way.

```python
def quicksort(values):
    """Return a sorted copy."""
    if len(values) <= 1:
        return values
    pivot = values[len(values) // 2]
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    larger = [value for value in values if value > pivot]
    return quicksort(smaller) + equal + quicksort(larger)


print(quicksort([5, 2, 9, 1, 7, 2]))
```

Output:

```text
[1, 2, 2, 5, 7, 9]
```

### One split, close up

```python
values = [5, 2, 9, 1, 7, 6]
pivot = values[3]
print("pivot", pivot, [v for v in values if v < pivot], [v for v in values if v > pivot])
pivot = values[0]
print("pivot", pivot, [v for v in values if v < pivot], [v for v in values if v > pivot])
```

Output:

```text
pivot 1 [] [5, 2, 9, 7, 6]
pivot 5 [2, 1] [9, 7, 6]
```

The first pivot is the smallest item, so nothing is really divided. If that happens every time, quicksort becomes O(n²). A random pivot makes such bad luck very unlikely.

## More examples

### Count the comparisons

```python
import random


def merge_count(values):
    """Return the sorted list and the number of comparisons."""
    if len(values) <= 1:
        return values, 0
    middle = len(values) // 2
    left, a = merge_count(values[:middle])
    right, b = merge_count(values[middle:])
    result, i, j, steps = [], 0, 0, a + b
    while i < len(left) and j < len(right):
        steps += 1
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    return result + left[i:] + right[j:], steps


random.seed(1)
for n in [100, 1000, 10_000]:
    data = [random.random() for _ in range(n)]
    ordered, steps = merge_count(data)
    assert ordered == sorted(data)
    print(f"{n:>6}: {steps:>7,} comparisons, against {n * (n - 1) // 2:>10,} for selection sort")
```

Output:

```text
   100:     549 comparisons, against      4,950 for selection sort
  1000:   8,679 comparisons, against    499,500 for selection sort
 10000: 120,463 comparisons, against 49,995,000 for selection sort
```

### Merge files that are already sorted

```python
from heapq import merge

station_1 = [("06:00", 21), ("12:00", 30)]
station_2 = [("07:30", 22), ("11:00", 28), ("18:00", 25)]
print(list(merge(station_1, station_2)))
```

Output:

```text
[('06:00', 21), ('07:30', 22), ('11:00', 28), ('12:00', 30), ('18:00', 25)]
```

The standard library's `merge` works one item at a time, so it can combine files too big for memory.

### The top few, without sorting everything

```python
from heapq import nlargest, nsmallest

yields = {"A": 4.2, "B": 3.6, "C": 5.0, "D": 4.8}
print(nlargest(2, yields, key=yields.get))
print(nsmallest(1, yields, key=yields.get))
```

Output:

```text
['C', 'D']
['B']
```

### Find the middle value by dividing

```python
def kth_smallest(values, k):
    """Return the kth smallest value, counting from 0."""
    pivot = values[len(values) // 2]
    smaller = [value for value in values if value < pivot]
    equal = [value for value in values if value == pivot]
    if k < len(smaller):
        return kth_smallest(smaller, k)
    if k < len(smaller) + len(equal):
        return pivot
    return kth_smallest([v for v in values if v > pivot], k - len(smaller) - len(equal))


heights = [165, 142, 158, 171, 149]
print(kth_smallest(heights, 2))
```

Output:

```text
158
```

This finds the median without sorting the whole list, because it only follows one side. On average that is O(n).

| Algorithm | Average | Worst | Extra memory | Stable? |
|---|---|---|---|---|
| Merge sort | O(n log n) | O(n log n) | O(n) | Yes |
| Quicksort | O(n log n) | O(n²) | Less, when done in place | No |
| Python's `sorted` | O(n log n) | O(n log n) | O(n) | Yes |

Python's `sorted` combines ideas from merge sort and insertion sort, and takes advantage of parts that are already in order.

## Common mistakes

- **Forgetting the base case.**
- **Losing duplicates in quicksort.** That's why we keep an `equal` list.
- **Using your own sort in real work.** Use `sorted`.

## Practical applications

Merging sensor logs, finding the top results in huge datasets, and the "divide and conquer" idea itself.

## Exercises

**Level 1**

1. What is the base case of merge sort?
2. What makes a pivot a bad choice?

**Level 2**

3. Make `merge_sort` sort from largest to smallest by changing one symbol.
4. Use divide and conquer to write `maximum(values)`, without `max`.

## Challenge

5. Count the **inversions** in a list: pairs that are in the wrong order. `[3, 1, 2]` has 2. First solve it in O(n²), then extend merge sort to do it in O(n log n).

## Summary

Divide and conquer splits a problem, solves the parts and combines them. It makes sorting O(n log n).

## Further reading

- [heapq](https://docs.python.org/3/library/heapq.html)

[← Previous](03-simple-sorting.md) | [Stage overview](../README.md) | [Next: Stacks and queues →](05-stacks-and-queues.md)

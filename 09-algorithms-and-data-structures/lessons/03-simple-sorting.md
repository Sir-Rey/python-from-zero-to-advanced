# Lesson 3: Simple sorting

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/03-simple-sorting.ipynb)

## Learning objectives

- Write bubble, selection and insertion sort.
- Compare how much work they do.

## Introduction

You'll always use `sorted()` in real programs. So why write your own? Because sorting is the best exercise for learning how algorithms work and how they compare.

## The idea in plain English

Imagine sorting a hand of cards:

- **Bubble sort:** go along the hand, swapping neighbours that are in the wrong order. Repeat.
- **Selection sort:** find the smallest card and put it first. Then the next smallest.
- **Insertion sort:** pick up cards one by one, and slide each into its place.

## Why it matters

These three are easy to understand but slow for large data: O(n²). The next lesson shows how to do much better.

## Bubble sort

### One pass

```python
values = [5, 2, 9, 1]
for i in range(len(values) - 1):
    if values[i] > values[i + 1]:
        values[i], values[i + 1] = values[i + 1], values[i]
    print(values)
```

Output:

```text
[2, 5, 9, 1]
[2, 5, 9, 1]
[2, 5, 1, 9]
```

After one pass, the largest value has "bubbled" to the end.

### The whole algorithm

```python
def bubble_sort(values):
    """Return a sorted copy."""
    result = values.copy()
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if result[i] > result[i + 1]:
                result[i], result[i + 1] = result[i + 1], result[i]
                swapped = True
        if not swapped:
            break
    return result


print(bubble_sort([5, 2, 9, 1]))
```

Output:

```text
[1, 2, 5, 9]
```

Each pass can stop one place earlier. If a pass makes no swaps, the list is sorted, and we stop.

## Selection sort

```python
def selection_sort(values):
    """Return a sorted copy."""
    result = values.copy()
    for start in range(len(result)):
        smallest = start
        for i in range(start + 1, len(result)):
            if result[i] < result[smallest]:
                smallest = i
        result[start], result[smallest] = result[smallest], result[start]
        print(result)
    return result


selection_sort([5, 2, 9, 1])
```

Output:

```text
[1, 2, 9, 5]
[1, 2, 9, 5]
[1, 2, 5, 9]
[1, 2, 5, 9]
```

After each step, one more item at the front is in its final place.

## Insertion sort

```python
def insertion_sort(values):
    """Return a sorted copy."""
    result = values.copy()
    for i in range(1, len(result)):
        card = result[i]
        position = i
        while position > 0 and result[position - 1] > card:
            result[position] = result[position - 1]
            position -= 1
        result[position] = card
        print(result)
    return result


insertion_sort([5, 2, 9, 1])
```

Output:

```text
[2, 5, 9, 1]
[2, 5, 9, 1]
[1, 2, 5, 9]
```

**How it works:** the front of the list is always sorted. Take the next card, move larger cards one place to the right, and drop it into the gap.

## More examples

### Count the comparisons

```python
def insertion_steps(values):
    result = values.copy()
    steps = 0
    for i in range(1, len(result)):
        card = result[i]
        position = i
        while position > 0:
            steps += 1
            if result[position - 1] <= card:
                break
            result[position] = result[position - 1]
            position -= 1
        result[position] = card
    return steps


n = 100
print("already sorted:", insertion_steps(list(range(n))))
print("reversed:", insertion_steps(list(range(n, 0, -1))))
```

Output:

```text
already sorted: 99
reversed: 4950
```

Insertion sort is superb on nearly sorted data, and slow on reversed data.

### Stable sorting

```python
samples = [("B", 5), ("A", 5), ("C", 3)]
print(sorted(samples, key=lambda sample: sample[1]))
```

Output:

```text
[('C', 3), ('B', 5), ('A', 5)]
```

B and A tie, and they keep their original order. Such a sort is called **stable**. Python's `sorted` and our insertion sort are stable.

### Use stability: sort twice

```python
plots = [("B", 2), ("A", 2), ("B", 1), ("A", 1)]
plots.sort(key=lambda plot: plot[1])
plots.sort(key=lambda plot: plot[0])
print(plots)
```

Output:

```text
[('A', 1), ('A', 2), ('B', 1), ('B', 2)]
```

Sort by the less important key first. The second sort keeps that order within each group.

### Test against Python

```python
import random


def insertion_sort(values):
    result = values.copy()
    for i in range(1, len(result)):
        card = result[i]
        position = i
        while position > 0 and result[position - 1] > card:
            result[position] = result[position - 1]
            position -= 1
        result[position] = card
    return result


for _ in range(200):
    data = [random.randint(-50, 50) for _ in range(random.randint(0, 20))]
    assert insertion_sort(data) == sorted(data)
print("200 random tests passed")
```

Output:

```text
200 random tests passed
```

Comparing with a trusted version on random data is an excellent way to test an algorithm. It includes empty lists and duplicates automatically.

### Why O(n²) hurts

```python
for n in [100, 10_000, 1_000_000]:
    comparisons = n * (n - 1) // 2
    print(f"{n:>9,} items: {comparisons:>15,} comparisons")
```

Output:

```text
      100 items:           4,950 comparisons
   10,000 items:      49,995,000 comparisons
1,000,000 items: 499,999,500,000 comparisons
```

| Algorithm | Best | Worst | Stable? |
|---|---|---|---|
| Bubble (with early stop) | O(n) | O(n²) | Yes |
| Selection | O(n²) | O(n²) | No |
| Insertion | O(n) | O(n²) | Yes |

## Common mistakes

- **Looking past the end.** `result[i + 1]` needs the loop to stop one item early.
- **Changing the caller's list.** Work on a copy, or say clearly that you don't.

## Practical applications

Insertion sort is used inside real sorting algorithms, including Python's own, for small pieces of data.

## Exercises

**Level 1**

1. After two passes of bubble sort, how many items are certainly in their final place?
2. Which of the three is best for a list that is almost sorted?

**Level 2**

3. Change `bubble_sort` to sort from largest to smallest.
4. Write a selection sort for a list of dictionaries that takes a `key` function.

## Challenge

5. Write **counting sort** for whole numbers from 0 to 100: count how often each occurs, then rebuild the list. What is its Big O, and why can't it sort decimals?

## Summary

Bubble, selection and insertion sort are simple but O(n²). Insertion sort is excellent for small or nearly sorted lists.

## Further reading

- [VisuAlgo: Sorting](https://visualgo.net/en/sorting) (watch them run)

[← Previous](02-searching.md) | [Stage overview](../README.md) | [Next: Fast sorting →](04-fast-sorting.md)

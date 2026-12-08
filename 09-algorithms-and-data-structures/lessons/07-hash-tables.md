# Lesson 7: Hash tables

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/09-algorithms-and-data-structures/07-hash-tables.ipynb)

## Learning objectives

- Explain how a dictionary finds a key so quickly.
- Build a simple hash table.
- Use `Counter` and `defaultdict`.

## Introduction

A dictionary with a million keys finds yours in about one step. No searching, no halving. How?

## The idea in plain English

A hotel doesn't search every room for your coat. The cloakroom gives you a ticket number, and the number says exactly which hook to look at.

A **hash function** turns any key into a number. That number says which **bucket** to look in. This structure is a **hash table**, and it is how Python's `dict` and `set` work.

## Why it matters

It is the most useful data structure in everyday programming, and it explains why keys can't be lists.

## A simple hash function

```python
def simple_hash(text, buckets):
    """Turn text into a bucket number."""
    return sum(ord(letter) for letter in text) % buckets


for crop in ["maize", "rice", "sorghum", "millet"]:
    print(crop, simple_hash(crop, 8))
```

Output:

```text
maize 6
rice 3
sorghum 5
millet 7
```

`ord` gives each character's number. We add them up, and `%` makes the result fit the number of buckets. The same key always gives the same bucket.

### Collisions

```python continue
print(simple_hash("ATG", 8), simple_hash("GTA", 8))
```

Output:

```text
4 4
```

Two different keys can land in the same bucket. That's a **collision**. The solution is simple: let each bucket hold a small list.

## Build a hash table

```python
class HashTable:
    """A simple dictionary."""

    def __init__(self, size=8):
        self.buckets = [[] for _ in range(size)]

    def _bucket(self, key):
        return self.buckets[hash(key) % len(self.buckets)]

    def __setitem__(self, key, value):
        bucket = self._bucket(key)
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def __getitem__(self, key):
        for existing_key, value in self._bucket(key):
            if existing_key == key:
                return value
        raise KeyError(key)


yields = HashTable()
yields["A"] = 4.2
yields["B"] = 3.6
yields["A"] = 4.4
print(yields["A"], yields["B"])
```

Output:

```text
4.4 3.6
```

**How it works:** `hash(key) % size` picks a bucket, using Python's built-in `hash`. We look only inside that bucket, which holds very few items. Setting a key that exists replaces its value.

### A missing key

```python error continue
yields["Z"]
```

Output:

```text
KeyError: 'Z'
```

### Too many items, too few buckets

```python
def longest_bucket(items, size):
    buckets = [0] * size
    for item in range(items):
        buckets[hash(item) % size] += 1
    return max(buckets)


for size in [8, 100, 1000]:
    print(f"1000 items in {size} buckets: up to {longest_bucket(1000, size)} in one")
```

Output:

```text
1000 items in 8 buckets: up to 125 in one
1000 items in 100 buckets: up to 10 in one
1000 items in 1000 buckets: up to 1 in one
```

With full buckets, lookups become slow again. So a real dictionary makes itself bigger as it fills up.

## Why keys can't change

```python
print(hash("maize") == hash("maize"))
print(hash((1, 2)) == hash((1, 2)))
try:
    hash([1, 2])
except TypeError as error:
    print(error)
```

Output:

```text
True
True
unhashable type: 'list'
```

If a key could change, its hash would change too, and Python would look in the wrong bucket.

### Your own objects as keys

```python
from dataclasses import dataclass


@dataclass(frozen=True)
class Position:
    row: int
    column: int


plants = {Position(1, 2): "maize"}
print(plants[Position(1, 2)])
```

Output:

```text
maize
```

A frozen dataclass can't change, so Python can hash it.

## More examples: useful dictionary types

### Counter

```python
from collections import Counter

counts = Counter("GATTACA")
print(counts["A"], counts["X"])
print(counts.most_common(2))
print(Counter(["rust", "rust"]) + Counter(["rust", "blight"]))
```

Output:

```text
3 0
[('A', 3), ('T', 2)]
Counter({'rust': 3, 'blight': 1})
```

`Counter` is the counting pattern, ready-made. Missing keys count as 0.

### defaultdict

```python
from collections import defaultdict

groups = defaultdict(list)
for variety, value in [("A", 4.2), ("B", 3.6), ("A", 4.6)]:
    groups[variety].append(value)
print(dict(groups))
```

Output:

```text
{'A': [4.2, 4.6], 'B': [3.6]}
```

`defaultdict(list)` creates an empty list for each new key, so the grouping pattern becomes one line.

### An index for fast lookups

```python
samples = [{"id": "S1", "ph": 6.4}, {"id": "S2", "ph": 5.1}, {"id": "S3", "ph": 7.0}]
by_id = {sample["id"]: sample for sample in samples}
print(by_id["S2"]["ph"])
```

Output:

```text
5.1
```

Build the index once in O(n). Every lookup after that is O(1).

### Join two datasets

```python
plots = [("P1", "A"), ("P2", "B"), ("P3", "A")]
prices = {"A": 4.0, "B": 3.5}
print([(plot, variety, prices[variety]) for plot, variety in plots])
```

Output:

```text
[('P1', 'A', 4.0), ('P2', 'B', 3.5), ('P3', 'A', 4.0)]
```

This is how databases and pandas can join tables quickly.

### Find sequences that match

```python
from collections import defaultdict

sequences = {"s1": "ATGC", "s2": "TTAA", "s3": "ATGC"}
names_by_sequence = defaultdict(list)
for name, sequence in sequences.items():
    names_by_sequence[sequence].append(name)
print([names for names in names_by_sequence.values() if len(names) > 1])
```

Output:

```text
[['s1', 's3']]
```

No pair of sequences was compared directly. The hash brought the identical ones together.

| Operation | List | Dictionary or set |
|---|---|---|
| Is it in there? | O(n) | O(1) on average |
| Add | O(1) at the end | O(1) on average |
| Find by position | O(1) | Not possible |
| In sorted order | After sorting | After sorting |

## Common mistakes

- **Saving `hash("text")` to a file.** It changes each time Python starts. For a lasting fingerprint, use `hashlib`.
- **Changing a dictionary's keys while looping over it.** Loop over `list(my_dict)` instead.

## Practical applications

Counting species, removing duplicates and joining field data with lab results.

## Exercises

**Level 1**

1. What is a collision?
2. Why can a tuple be a key when a list can't?

**Level 2**

3. Add `__contains__` to `HashTable`.
4. Use `Counter` to find the most common three-letter piece in `"ATGATGCCATG"`.

## Challenge

5. Group words that are made of the same letters, such as `"listen"` and `"silent"`. Hint: what could both words have as a shared key?

## Summary

A hash function turns a key into a bucket number, so lookups take about one step. `Counter` and `defaultdict` cover common jobs.

## Further reading

- [collections](https://docs.python.org/3/library/collections.html)

[← Previous](06-linked-lists.md) | [Stage overview](../README.md) | [Next: Trees →](08-trees.md)

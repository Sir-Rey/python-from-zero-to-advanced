# Lesson 1: Mutability, copying and memory

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/01-mutability-and-copying.ipynb)

## Learning objectives

- Tell mutable from immutable objects.
- Choose between a shallow and a deep copy.
- Explain how Python cleans up memory.

## Introduction

You have met several surprises: a "backup" list that changed, a shared default list, a grid whose rows changed together. They all have one explanation.

## The idea in plain English

A variable is a **label**, not a box. Several labels can be tied to one object. If the object can change (**mutable**), everyone holding a label sees the change. If it can't (**immutable**), sharing is harmless.

| Mutable | Immutable |
|---|---|
| `list`, `dict`, `set`, most of your own objects | `int`, `float`, `str`, `bool`, `tuple`, `None` |

## Why it matters

These bugs give no error message. They simply produce wrong data.

## Simple examples

### Same object, or just equal?

```python
a = [1, 2]
b = a
c = [1, 2]
print(a == c, a is c)
print(a == b, a is b)
```

Output:

```text
True False
True True
```

`==` asks "do they look the same?", and `is` asks "are they the same object?"

### Mutable: the change is shared

```python continue
b.append(3)
print(a, c)
```

Output:

```text
[1, 2, 3] [1, 2]
```

### Immutable: a new object is made

```python
x = 5
y = x
y += 1
print(x, y)

name = "maize"
upper_name = name.upper()
print(name, upper_name)
```

Output:

```text
5 6
maize MAIZE
```

### += behaves differently for lists and tuples

```python
numbers = [1, 2]
same_list = numbers
numbers += [3]
print(same_list)

pair = (1, 2)
same_tuple = pair
pair += (3,)
print(same_tuple, pair)
```

Output:

```text
[1, 2, 3]
(1, 2) (1, 2, 3)
```

The list was changed in place. The tuple can't change, so `pair` was moved to a new tuple.

## Copying

### A shallow copy

```python
field = {"name": "North", "yields": [4.2, 3.9]}
copied = field.copy()
copied["name"] = "South"
copied["yields"].append(99)
print(field)
```

Output:

```text
{'name': 'North', 'yields': [4.2, 3.9, 99]}
```

The name is safe, but the 99 leaked into the original. A **shallow** copy duplicates only the outer container. Both dictionaries still hold a label to the same inner list.

### A deep copy

```python
import copy

field = {"name": "North", "yields": [4.2, 3.9]}
copied = copy.deepcopy(field)
copied["yields"].append(99)
print(field["yields"])
print(copied["yields"])
```

Output:

```text
[4.2, 3.9]
[4.2, 3.9, 99]
```

`deepcopy` duplicates everything, at every level. It is slower, so use it only for nested data.

### Four ways to make a shallow copy of a list

```python
original = [1, 2, 3]
copies = [original.copy(), original[:], list(original), [*original]]
original.append(4)
print(copies)
```

Output:

```text
[[1, 2, 3], [1, 2, 3], [1, 2, 3], [1, 2, 3]]
```

## More examples

### A function that changes its input

```python
def add_total(row):
    row["total"] = sum(row["values"])
    return row


row = {"values": [1, 2]}
add_total(row)
print(row)
```

Output:

```text
{'values': [1, 2], 'total': 3}
```

### A safer version

```python
def add_total(row):
    return {**row, "total": sum(row["values"])}


row = {"values": [1, 2]}
print(add_total(row))
print(row)
```

Output:

```text
{'values': [1, 2], 'total': 3}
{'values': [1, 2]}
```

`{**row, "total": ...}` builds a new dictionary, so the original stays clean.

### A tuple can hold something that changes

```python
record = ("A1", [4.2])
record[1].append(3.9)
print(record)
```

Output:

```text
('A1', [4.2, 3.9])
```

The tuple still holds the same two objects. One of them happens to be a list.

### Only unchangeable things can be keys

```python error
yields = {("A", 1): 4.2}
print(yields[("A", 1)])
yields[["A", 2]] = 3.9
```

Output:

```text
4.2
TypeError: unhashable type: 'list'
```

"Unhashable" means Python can't use it as a key. Stage 09 explains hashing.

## Memory management

Python counts the labels on each object. When none are left, the object is removed. This is called **reference counting**. A **garbage collector** handles the rare case of objects that point at each other. You almost never need to think about it, except with very large data:

```python
import sys

numbers = list(range(1_000_000))
lazy_numbers = range(1_000_000)
print(sys.getsizeof(numbers) > 1_000_000)
print(sys.getsizeof(lazy_numbers) < 100)
del numbers
```

Output:

```text
True
True
```

The list stores a million items. The `range` stores only its start, stop and step. `del` removes a label, which lets Python free the memory.

> **Coming from R?** R copies data when you change it, so `b <- a` is always safe. Python doesn't. This is one of the biggest differences between the two languages.

## Common mistakes

- Using `is` to compare values. Keep it for `None`, as in `x is None`.
- Using `.copy()` on nested data and expecting a full copy.
- Changing a list that someone passed to your function, without saying so.

## Practical applications

In pandas and NumPy you often choose between changing data in place and making a copy. The same rules apply.

## Exercises

**Level 1**

1. Which are mutable: a string, a dictionary, a tuple, a set?
2. What does this print?

```python exercise
a = [[1], [2]]
b = a.copy()
b[0].append(9)
b.append([3])
print(a)
```

**Level 2**

3. Write `without_missing(readings)`, which returns a new list without `None` and leaves the original alone. Prove it with `assert`.
4. Make a 3 by 3 grid of zeros in which changing one cell doesn't change other rows.

## Challenge

5. Write `update_plot(plot, **changes)`, which returns a changed deep copy of a nested dictionary and never touches the original. Test it with a plot that contains a list.

## Summary

Variables are labels. Changes to mutable objects are seen through every label. Use `.copy()` for flat data and `copy.deepcopy()` for nested data.

## Further reading

- [copy](https://docs.python.org/3/library/copy.html)

[Stage overview](../README.md) | [Next: Unpacking and advanced comprehensions →](02-unpacking-and-comprehensions.md)

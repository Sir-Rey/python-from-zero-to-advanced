# Lesson 3: Tuples and unpacking

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/03-data-structures/03-tuples.ipynb)

## Learning objectives

- Create a tuple.
- Unpack values into separate names.
- Decide between a list and a tuple.

## Introduction

Some values belong together and shouldn't change: a latitude and longitude, or the width and height of an image. A **tuple** is made for that.

## The idea in plain English

A tuple is a sealed packet. You can look inside, but you can't add, remove or swap anything. A list is an open box.

## Why it matters

If something should never change, a tuple makes sure it doesn't. Python also uses tuples behind the scenes, as you saw with `zip`.

## Syntax and simple examples

```python
field_location = (5.65, -0.19)
print(field_location[0])
print(len(field_location))

latitude, longitude = field_location
print(longitude)
```

Output:

```text
5.65
2
-0.19
```

**Line by line:** round brackets and commas make the tuple. Indexing works as with lists. The line with two names on the left is **unpacking**: the first value goes to the first name, and the second to the second.

### Swapping

```python
first = "A"
second = "B"
first, second = second, first
print(first, second)
```

Output:

```text
B A
```

Python builds the pair on the right first, then unpacks it. This solves the Stage 01 swap challenge in one line.

### Unpacking in a loop

```python
samples = [("S1", 6.4), ("S2", 5.1)]
for name, ph in samples:
    print(f"{name} has pH {ph}")
```

Output:

```text
S1 has pH 6.4
S2 has pH 5.1
```

## List or tuple?

| Use a list when | Use a tuple when |
|---|---|
| Items are the same kind of thing | Each position means something different |
| You will add, remove or sort | The values belong together and stay fixed |
| 200 plant heights | (latitude, longitude) |

> **Coming from R?** R has no direct match. Unpacking is like assigning several parts of a list to names in one step.

## Common mistakes

**Trying to change one:**

```python error
location = (5.65, -0.19)
location[0] = 6.0
```

Output:

```text
TypeError: 'tuple' object does not support item assignment
```

**The one-item tuple.** The comma makes the tuple, not the brackets:

```python
print(type((5)))
print(type((5,)))
```

Output:

```text
<class 'int'>
<class 'tuple'>
```

**The wrong number of names:**

```python error
latitude, longitude = (5.65, -0.19, 61)
```

Output:

```text
ValueError: too many values to unpack (expected 2)
```

Newer Python versions add a few more words to this message.

## Practical applications

Coordinates, image sizes, red-green-blue colours, and a start and end date.

## Exercises

**Level 1**

1. Which of these are tuples: `(1, 2)`, `[1, 2]`, `("a")`, `("a",)`?
2. After `a, b, c = (7, 8, 9)`, what is `b`?

**Level 2**

3. An image has the size `(1920, 1080)`. Unpack it into `width` and `height`, and print the number of pixels.
4. Loop through `[("maize", 3.5), ("rice", 7.0)]` and print each crop with its price to 2 decimal places.

## Challenge

5. From `[(2, 3), (10, 1), (4, 4)]`, where each pair is a width and height, print the pair with the largest area.

## Summary

Tuples group values that stay fixed. Unpacking gives each value its own name.

## Further reading

- [The Python Tutorial: Tuples and Sequences](https://docs.python.org/3/tutorial/datastructures.html#tuples-and-sequences)

[← Previous](02-slicing-and-looping.md) | [Stage overview](../README.md) | [Next: Dictionaries →](04-dictionaries.md)

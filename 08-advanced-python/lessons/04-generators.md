# Lesson 4: Generators

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/04-generators.ipynb)

## Learning objectives

- Write a generator with `yield`.
- Explain lazy evaluation.
- Build a processing pipeline.

## Introduction

Imagine analysing a 50 GB sensor log on a laptop with 8 GB of memory. You can't load it all. A **generator** handles one piece at a time.

## The idea in plain English

A normal function is a factory that makes 1,000 loaves and delivers them all at once. A generator is a baker who makes one loaf each time you ask, and remembers where they stopped.

`return` ends a function. `yield` **pauses** it.

## Why it matters

Generators use very little memory, start giving results at once, and are much shorter than iterator classes.

## Simple examples

### Your first generator

```python
def countdown(n):
    while n > 0:
        yield n
        n -= 1


for number in countdown(3):
    print(number)
```

Output:

```text
3
2
1
```

### Watch it pause

```python
def steps():
    print("  starting")
    yield "first"
    print("  continuing")
    yield "second"
    print("  finishing")


generator = steps()
print("nothing has run yet")
print(next(generator))
print(next(generator))
```

Output:

```text
nothing has run yet
  starting
first
  continuing
second
```

**Line by line:** calling `steps()` runs nothing. It only creates the generator. Each `next` runs to the following `yield` and pauses there. "finishing" never prints, because we didn't ask a third time.

### An endless supply

```python
from itertools import islice


def sample_codes(prefix):
    number = 1
    while True:
        yield f"{prefix}-{number:03d}"
        number += 1


codes = sample_codes("GH")
print(next(codes), next(codes))
print(list(islice(codes, 3)))
```

Output:

```text
GH-001 GH-002
['GH-003', 'GH-004', 'GH-005']
```

`while True` is safe here, because the generator pauses after every code.

## Generator expressions

```python
squares_list = [n**2 for n in range(5)]
squares_lazy = (n**2 for n in range(5))
print(squares_list)
print(sum(squares_lazy))
```

Output:

```text
[0, 1, 4, 9, 16]
30
```

Round brackets in place of square ones make a generator. It never builds the full list. Inside a function call you can leave out the extra brackets:

```python
print(sum(n**2 for n in range(1_000_000)) > 0)
print(max(len(word) for word in ["maize", "sorghum"]))
```

Output:

```text
True
7
```

## More examples

### Read a large file

```python
from pathlib import Path

Path("sensor.txt").write_text("21.5\nerror\n29.0\n\n35.5\n", encoding="utf-8")


def read_lines(path):
    """Yield each line that isn't empty."""
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                yield line.strip()


print(list(read_lines("sensor.txt")))
```

Output:

```text
['21.5', 'error', '29.0', '35.5']
```

### A pipeline

```python continue
def to_numbers(lines):
    """Yield the lines that are numbers."""
    for line in lines:
        try:
            yield float(line)
        except ValueError:
            pass


def above(values, limit):
    """Yield the values above a limit."""
    for value in values:
        if value > limit:
            yield value


hot = above(to_numbers(read_lines("sensor.txt")), 28)
print(list(hot))
```

Output:

```text
[29.0, 35.5]
```

Each value travels through the whole pipeline before the next one starts. It works the same for 5 lines or 5 billion. (Here `pass` skips bad lines silently. In real work, count them.)

### A running mean

```python
def running_mean(values):
    """Yield the mean of everything seen so far."""
    total = 0
    for count, value in enumerate(values, start=1):
        total += value
        yield total / count


print([round(mean, 1) for mean in running_mean([4, 6, 11])])
```

Output:

```text
[4.0, 5.0, 7.0]
```

### Codons from DNA

```python
def codons(sequence):
    """Yield groups of three bases."""
    for start in range(0, len(sequence) - 2, 3):
        yield sequence[start : start + 3]


print(list(codons("ATGAAATAG")))
```

Output:

```text
['ATG', 'AAA', 'TAG']
```

### Hand over with yield from

```python
def flatten(items):
    """Yield every value from nested lists."""
    for item in items:
        if isinstance(item, list):
            yield from flatten(item)
        else:
            yield item


print(list(flatten([1, [2, [3, 4]], 5])))
```

Output:

```text
[1, 2, 3, 4, 5]
```

`yield from` passes on everything that another generator produces.

## List or generator?

| Use a list when | Use a generator when |
|---|---|
| You need the data more than once | You go through it once |
| You need `len`, sorting or positions | The data is huge or endless |

## Common mistakes

- **Using it twice.** Like all iterators, a generator runs out.
- **Expecting code to run when you call the function.** It starts at the first `next` or loop.

> **Coming from R?** Base R has nothing quite like this. The `coro` package adds generators.

## Practical applications

In PyTorch, a `DataLoader` supplies batches of images in this way, so the whole dataset never needs to fit in memory.

## Exercises

**Level 1**

1. What is the difference between `return` and `yield`?
2. Is `(n for n in range(3))` a tuple?

**Level 2**

3. Write a generator `evens(limit)` that gives the even numbers from 0 up to the limit.
4. Write a generator `read_fasta(lines)` that yields `(name, sequence)` pairs.

## Challenge

5. Write `moving_average(values, size)`, a generator that gives the mean of each window of `size` neighbouring values. Keep only one window in memory.

## Summary

`yield` pauses a function and hands out one value. Chain generators to process data of any size.

## Further reading

- [The Python Tutorial: Generators](https://docs.python.org/3/tutorial/classes.html#generators)

[← Previous](03-iterators.md) | [Stage overview](../README.md) | [Next: Closures and functional tools →](05-closures-and-functional-tools.md)

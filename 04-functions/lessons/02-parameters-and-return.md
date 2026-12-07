# Lesson 2: Parameters and return

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/04-functions/02-parameters-and-return.ipynb)

## Learning objectives

- Pass values into a function.
- Get a result back with `return`.
- Explain the difference between `return` and `print`.

## Introduction

A function that always does exactly the same thing is of limited use. A calculator that could only add 2 and 3 wouldn't sell. Functions become powerful when you can give them **inputs** and get an **output** back.

## The idea in plain English

A function is like a machine: put grain in, get flour out. The opening where grain goes in is a **parameter**. The actual grain is an **argument**. The flour is the **return value**.

## Why it matters

Functions that take inputs and return outputs can be combined, like machines on a production line.

## Syntax

```text
def function_name(parameter_1, parameter_2):
    return result
```

## Simple example

```python
def plot_area(length_m, width_m):
    return length_m * width_m


area = plot_area(5, 3)
print(area)
print(plot_area(10, 2) + plot_area(4, 4))
```

Output:

```text
15
36
```

**Line by line:** `length_m` and `width_m` are parameters, names that exist inside the function. Calling `plot_area(5, 3)` sets them to 5 and 3, matched by position. `return` hands back 15, and `area` is set to it. In the last line, two results are added: 20 + 16.

## return is not print

This is the most common confusion about functions.

```python
def show_double(n):
    print(n * 2)


def get_double(n):
    return n * 2


result_1 = show_double(5)
result_2 = get_double(5)
print(result_1)
print(result_2)
```

Output:

```text
10
None
10
```

**Line by line:** `show_double` displays 10 but hands nothing back, so `result_1` is `None`. `get_double` displays nothing but hands back 10.

`print` shows a value to **people**. `return` gives a value to **the program**. Functions that calculate should usually return.

## return ends the function

```python
def soil_class(ph):
    if ph < 0 or ph > 14:
        return "invalid"
    if ph < 7:
        return "acidic"
    if ph > 7:
        return "alkaline"
    return "neutral"


print(soil_class(5.5), soil_class(7), soil_class(20))
```

Output:

```text
acidic neutral invalid
```

Once Python reaches a `return`, it leaves the function at once. That's why no `elif` is needed here.

## Returning several values

```python
def smallest_and_largest(values):
    ordered = sorted(values)
    return ordered[0], ordered[-1]


low, high = smallest_and_largest([158, 142, 171])
print(low, high)
```

Output:

```text
142 171
```

The function returns a tuple, and we unpack it.

> **Coming from R?** R returns the last value automatically. Python doesn't: without `return`, you get `None`.

## Common mistakes

```python error
def plot_area(length_m, width_m):
    return length_m * width_m


plot_area(5)
```

Output:

```text
TypeError: plot_area() missing 1 required positional argument: 'width_m'
```

Others: printing instead of returning, and writing code after a `return` in the same block, where it never runs.

## Practical applications

```python
def gc_percent(sequence):
    gc_count = sequence.count("G") + sequence.count("C")
    return gc_count / len(sequence) * 100


for dna in ["ATGC", "GGGC", "ATTA"]:
    print(dna, gc_percent(dna))
```

Output:

```text
ATGC 50.0
GGGC 100.0
ATTA 0.0
```

## Exercises

**Level 1**

1. In `plot_area(5, 3)`, are 5 and 3 parameters or arguments?
2. What does this print?

```python exercise
def add(a, b):
    a + b


print(add(2, 3))
```

**Level 2**

3. Write `to_fahrenheit(celsius)`, and test it with 0 and 100.
4. Write `mean(values)`, which returns the average of a list, or `None` if the list is empty.

## Challenge

5. Write `yield_t_per_ha(grain_kg, length_m, width_m)`. Inside it, call `plot_area`. For 6.3 kg from a 5 by 3 m plot, the answer is about 4.2.

## Summary

Parameters bring values in, and `return` sends a result out. Return from functions that calculate, and print where you want to show something.

## Further reading

- [Built-in functions](https://docs.python.org/3/library/functions.html) (see how each one lists its parameters)

[← Previous](01-what-functions-are.md) | [Stage overview](../README.md) | [Next: Default and keyword arguments →](03-default-and-keyword-arguments.md)

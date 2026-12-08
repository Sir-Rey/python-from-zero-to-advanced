# Lesson 5: Closures and functional tools

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/05-closures-and-functional-tools.ipynb)

## Learning objectives

- Treat functions as values.
- Write a closure.
- Use `map`, `filter`, `reduce` and `partial`.

## Introduction

You have already passed functions around, as in `key=len`. Now you'll write functions that **create** functions. That is the last step before decorators.

## The idea in plain English

A **closure** is a function with a backpack. When it's created, it packs the variables it needs from its surroundings, and still has them long afterwards.

**Functional programming** is a style that builds programs from small functions that take input, return output and change nothing else.

## Why it matters

Functions without side effects are easy to test, combine and trust.

## Functions are values

```python
def double(n):
    return n * 2


also_double = double
print(also_double(5))

tools = {"double": double, "absolute": abs}
print(tools["absolute"](-7))
```

Output:

```text
10
7
```

You can give a function a second name, or store it in a dictionary.

### A function that takes a function

```python
def apply_to_all(function, values):
    return [function(value) for value in values]


print(apply_to_all(abs, [-1, 2, -3]))
print(apply_to_all(lambda cm: cm / 100, [142, 165]))
```

Output:

```text
[1, 2, 3]
[1.42, 1.65]
```

## Closures

```python
def make_converter(factor):
    def convert(value):
        return value * factor

    return convert


kg_to_g = make_converter(1000)
ha_to_m2 = make_converter(10_000)
print(kg_to_g(2.5))
print(ha_to_m2(0.5))
```

Output:

```text
2500.0
5000.0
```

**Line by line:** `make_converter` defines an inner function and **returns it** without calling it. Each returned function remembers its own `factor`, although `make_converter` finished long ago.

### A configurable check

```python
def in_range(low, high):
    return lambda value: low <= value <= high


valid_ph = in_range(0, 14)
valid_damage = in_range(0, 100)
print(valid_ph(15), valid_damage(15))
```

Output:

```text
False True
```

### Remembering a changing value

```python
def make_counter():
    count = 0

    def add_one():
        nonlocal count
        count += 1
        return count

    return add_one


birds = make_counter()
bees = make_counter()
print(birds(), birds(), bees())
```

Output:

```text
1 2 1
```

`nonlocal` lets the inner function change a variable of the outer one. Each counter has its own `count`.

## map, filter and reduce

```python
from functools import reduce

heights = [142, 165, 158]
print(list(map(lambda cm: cm / 100, heights)))
print(list(filter(lambda cm: cm > 150, heights)))
print(reduce(lambda a, b: a * b, [2, 3, 4]))
```

Output:

```text
[1.42, 1.65, 1.58]
[165, 158]
24
```

| Tool | What it does | Usual alternative |
|---|---|---|
| `map(f, items)` | Applies `f` to each item | `[f(x) for x in items]` |
| `filter(f, items)` | Keeps items where `f` is true | `[x for x in items if f(x)]` |
| `reduce(f, items)` | Combines items two at a time | A loop, `sum` or `math.prod` |

Most Python programmers prefer comprehensions. `map` is neat when the function already exists:

```python
print(list(map(float, ["4.2", "3.6"])))
```

Output:

```text
[4.2, 3.6]
```

### How reduce works

```python
from functools import reduce


def add_and_show(a, b):
    print(f"{a} + {b}")
    return a + b


print(reduce(add_and_show, [5, 10, 20]))
```

Output:

```text
5 + 10
15 + 20
35
```

## More examples

### Fix some arguments with partial

```python
from functools import partial


def yield_t_per_ha(grain_kg, area_m2):
    return grain_kg / 1000 / (area_m2 / 10_000)


standard_plot = partial(yield_t_per_ha, area_m2=15)
print(round(standard_plot(6.3), 2), round(standard_plot(7.5), 2))
```

Output:

```text
4.2 5.0
```

### A list of steps

```python
def clean(text, steps):
    for step in steps:
        text = step(text)
    return text


steps = [str.strip, str.lower, lambda text: text.replace(" ", "_")]
print(clean("  Plant Height ", steps))
print(clean("Yield", steps))
```

Output:

```text
plant_height
yield
```

Adding a step means adding one item to a list.

### Pure or not?

```python
log = []


def impure_add(a, b):
    log.append(a)
    return a + b


def pure_add(a, b):
    return a + b


print(impure_add(1, 2), pure_add(1, 2), log)
```

Output:

```text
3 3 [1]
```

`pure_add` only returns a result. `impure_add` also changes something outside itself, which is called a **side effect**. Keep side effects few and obvious.

> **Coming from R?** R is a functional language at heart. These match `Map()`, `Filter()` and `Reduce()`, and closures work the same way.

## Common mistakes

**Closures made in a loop** look up the variable later, when it has changed:

```python
functions = [lambda: n for n in range(3)]
print([function() for function in functions])

functions = [lambda n=n: n for n in range(3)]
print([function() for function in functions])
```

Output:

```text
[2, 2, 2]
[0, 1, 2]
```

The default `n=n` stores the value at that moment.

## Practical applications

Building cleaning pipelines, and creating families of similar functions with different settings.

## Exercises

**Level 1**

1. What does a closure remember?
2. Rewrite `list(map(lambda x: x + 1, nums))` as a comprehension.

**Level 2**

3. Write `make_greeter(greeting)`, so that `make_greeter("Hello")("Ama")` returns `"Hello, Ama"`.
4. Use `reduce` to find the longest word in a list.

## Challenge

5. Write `compose(*functions)`, which returns one function that applies them all from left to right.

## Summary

Functions are values. A closure remembers the variables around it. Prefer small functions without side effects.

## Further reading

- [Functional Programming HOWTO](https://docs.python.org/3/howto/functional.html)
- [functools](https://docs.python.org/3/library/functools.html)

[← Previous](04-generators.md) | [Stage overview](../README.md) | [Next: Decorators →](06-decorators.md)

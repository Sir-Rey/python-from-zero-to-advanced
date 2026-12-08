# Lesson 2: \_\_init\_\_, attributes and methods

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/02-init-and-methods.ipynb)

## Learning objectives

- Set up an object with `__init__`.
- Write methods that use and change attributes.

## Introduction

In the last lesson, we created an empty object and then filled it in. It's easy to forget a step. `__init__` makes sure every object starts complete.

## The idea in plain English

`__init__` is the registration desk. When a new object arrives, it must hand over its details before it goes any further. The name has two underscores on each side and is short for "initialise". It is often called the **constructor**.

## Why it matters

Every object is ready to use from the first moment.

## Simple examples

```python
class Plot:
    """One plot in a field trial."""

    def __init__(self, name, length_m, width_m):
        self.name = name
        self.length_m = length_m
        self.width_m = width_m


plot = Plot("A1", 5, 3)
print(plot.name)
print(plot.length_m * plot.width_m)
```

Output:

```text
A1
15
```

**Line by line:** `Plot("A1", 5, 3)` creates an object, and Python calls `__init__` with your three values. `self.name = name` takes the value that came in and **stores it on the object**. Without `self.`, it would be a local variable, and would be lost when `__init__` ended.

### Now it can't be incomplete

```python error continue
Plot("A2", 5)
```

Output:

```text
TypeError: Plot.__init__() missing 1 required positional argument: 'width_m'
```

### Add methods

```python
class Plot:
    """One plot in a field trial."""

    def __init__(self, name, length_m, width_m, grain_kg=0):
        self.name = name
        self.length_m = length_m
        self.width_m = width_m
        self.grain_kg = grain_kg

    def area(self):
        """Return the area in square metres."""
        return self.length_m * self.width_m

    def yield_t_per_ha(self):
        """Return the grain yield in tonnes per hectare."""
        return (self.grain_kg / 1000) / (self.area() / 10_000)


plot = Plot("A1", 5, 3, grain_kg=6.3)
print(plot.area())
print(f"{plot.yield_t_per_ha():.2f}")
```

Output:

```text
15
4.20
```

Methods reach the data through `self`, so you don't pass it in. One method can call another with `self.area()`. Defaults work as in any function.

## More examples

### Many objects

```python continue
plots = [Plot("A1", 5, 3, 6.3), Plot("A2", 5, 3, 5.1), Plot("A3", 4, 4, 8.0)]
for plot in plots:
    print(f"{plot.name}: {plot.yield_t_per_ha():.2f} t/ha")
```

Output:

```text
A1: 4.20 t/ha
A2: 3.40 t/ha
A3: 5.00 t/ha
```

### Sort and filter objects

```python continue
best = max(plots, key=lambda plot: plot.yield_t_per_ha())
print("Best:", best.name)
print("Large:", [plot.name for plot in plots if plot.area() > 15])
```

Output:

```text
Best: A3
Large: ['A3']
```

### Methods with parameters

```python
class SeedBag:
    """A bag of seeds that can be used and refilled."""

    def __init__(self, crop, seeds):
        self.crop = crop
        self.seeds = seeds

    def use(self, number):
        """Take seeds out, if there are enough."""
        if number > self.seeds:
            raise ValueError(f"only {self.seeds} seeds left")
        self.seeds -= number

    def refill(self, number):
        """Add seeds."""
        self.seeds += number


bag = SeedBag("sorghum", 100)
bag.use(30)
bag.refill(10)
print(bag.seeds)
```

Output:

```text
80
```

### The object enforces its own rules

```python continue
try:
    bag.use(500)
except ValueError as error:
    print("Refused:", error)
print(bag.seeds)
```

Output:

```text
Refused: only 80 seeds left
80
```

### An attribute can be a list

```python
class Sensor:
    """A temperature sensor that stores its readings."""

    def __init__(self, location):
        self.location = location
        self.readings = []

    def record(self, value):
        self.readings.append(value)

    def mean(self):
        """Return the mean reading, or None if there are none."""
        if not self.readings:
            return None
        return sum(self.readings) / len(self.readings)


greenhouse = Sensor("Greenhouse 1")
print(greenhouse.mean())
for value in [21, 24, 27]:
    greenhouse.record(value)
print(greenhouse.location, greenhouse.mean())
```

Output:

```text
None
Greenhouse 1 24.0
```

`self.readings = []` is not a parameter. Every sensor simply starts with its own empty list.

### Build objects from a file

```python
import csv
from pathlib import Path


class Sample:
    """A soil sample."""

    def __init__(self, name, ph):
        self.name = name
        self.ph = float(ph)

    def is_acidic(self):
        return self.ph < 7


Path("soil.csv").write_text("name,ph\nS1,6.4\nS2,7.8\n", encoding="utf-8")
with open("soil.csv", newline="", encoding="utf-8") as file:
    samples = [Sample(row["name"], row["ph"]) for row in csv.DictReader(file)]

for sample in samples:
    print(sample.name, sample.is_acidic())
```

Output:

```text
S1 True
S2 False
```

The conversion to a number happens once, inside `__init__`.

## Common mistakes

**Forgetting `self.` when storing a value:**

```python error
class Crop:
    def __init__(self, name):
        name = name


print(Crop("maize").name)
```

Output:

```text
AttributeError: 'Crop' object has no attribute 'name'
```

**Writing `_init_` with single underscores.** Python doesn't recognise it, and never calls it.

**Forgetting the brackets on a method.** `plot.area` is the method itself, while `plot.area()` calls it.

## Practical applications

Anything with a state and rules: stock in a seed store, an instrument, or a game character.

## Exercises

**Level 1**

1. When is `__init__` called?
2. Why does `self.name = name` need `self.`?

**Level 2**

3. Write a class `Rectangle` with a width and height, and methods `area` and `perimeter`.
4. Write a class `Student` with a name and a list of scores that starts empty. Add the methods `add_score` and `average`.

## Challenge

5. Write a class `WaterTank` with a capacity and a level that starts at 0. `fill(litres)` never goes above the capacity, and returns how much overflowed. `drain(litres)` never goes below 0, and returns how much really came out.

## Summary

`__init__` gives every object its starting attributes. Methods use and change them through `self`.

## Further reading

- [The Python Tutorial: Class Objects](https://docs.python.org/3/tutorial/classes.html#class-objects)

[← Previous](01-why-objects.md) | [Stage overview](../README.md) | [Next: Class variables →](03-class-variables.md)

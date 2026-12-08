# Lesson 3: Instance and class variables

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/03-class-variables.ipynb)

## Learning objectives

- Tell instance variables from class variables.
- Share a constant between all objects.
- Create objects in other ways with a class method.

## Introduction

Every plot has its own name. But the number of square metres in a hectare is the same for all of them. Where should that go?

## The idea in plain English

In a classroom, each student has their own notebook (**instance variable**). There is one whiteboard that everyone can read (**class variable**).

## Why it matters

Class variables hold shared constants and settings. Used by mistake, they cause confusing bugs.

## Simple example

```python
class Plot:
    """One plot in a field trial."""

    SQUARE_METRES_PER_HECTARE = 10_000

    def __init__(self, name, area_m2):
        self.name = name
        self.area_m2 = area_m2

    def hectares(self):
        return self.area_m2 / self.SQUARE_METRES_PER_HECTARE


plot = Plot("A1", 2500)
print(plot.hectares())
print(Plot.SQUARE_METRES_PER_HECTARE)
```

Output:

```text
0.25
10000
```

**Line by line:** the constant is written in the class but outside any method, so there is one copy for everyone. `self.name` is set in `__init__`, so each object has its own. You can read a class variable through an object or through the class.

## More examples

### Count the objects created

```python
class Sample:
    """A sample that gets its own number."""

    created = 0

    def __init__(self, site):
        Sample.created += 1
        self.number = Sample.created
        self.site = site


samples = [Sample("North"), Sample("South"), Sample("North")]
print([sample.number for sample in samples])
print(Sample.created)
```

Output:

```text
[1, 2, 3]
3
```

To **change** the shared value, write `Sample.created`, not `self.created`.

### What happens with self

```python
class Tractor:
    fuel = "diesel"


first = Tractor()
second = Tractor()
first.fuel = "electric"
print(first.fuel, second.fuel, Tractor.fuel)
```

Output:

```text
electric diesel diesel
```

Assigning through an object creates a new instance variable on **that object only**. The shared one is unchanged.

### Change it for everyone

```python continue
Tractor.fuel = "biodiesel"
print(first.fuel, second.fuel)
```

Output:

```text
electric biodiesel
```

`first` keeps its own value. `second` has none, so it uses the shared one.

## The shared list trap

```python
class Sensor:
    readings = []

    def record(self, value):
        self.readings.append(value)


north = Sensor()
south = Sensor()
north.record(21)
print(south.readings)
```

Output:

```text
[21]
```

South has a reading it never took! There is one list, shared by both. Create it in `__init__` instead:

```python
class Sensor:
    def __init__(self):
        self.readings = []

    def record(self, value):
        self.readings.append(value)


north = Sensor()
south = Sensor()
north.record(21)
print(north.readings, south.readings)
```

Output:

```text
[21] []
```

**Rule:** lists, dictionaries and sets go in `__init__`. Class variables are for constants.

## Class methods: another way to create objects

Sometimes your data arrives in a different form, such as a line of text. A line starting with `@` above a function is a **decorator**: it changes how the function behaves. Stage 08 explains how they work. For now, use `@classmethod` as a recipe:

```python
class Plot:
    """One plot in a field trial."""

    def __init__(self, name, length_m, width_m):
        self.name = name
        self.length_m = length_m
        self.width_m = width_m

    @classmethod
    def from_text(cls, text):
        """Create a plot from text such as 'A1,5,3'."""
        name, length, width = text.split(",")
        return cls(name, float(length), float(width))


plot_1 = Plot("A1", 5, 3)
plot_2 = Plot.from_text("B2,4,6")
print(plot_2.name, plot_2.length_m * plot_2.width_m)
```

Output:

```text
B2 24.0
```

A class method receives the **class** (`cls`) instead of an object. `cls(...)` is the same as `Plot(...)`.

### A second starting point

```python continue
lines = ["A1,5,3", "A2,5,4"]
plots = [Plot.from_text(line) for line in lines]
print([plot.width_m for plot in plots])
```

Output:

```text
[3.0, 4.0]
```

## Static methods: a helper in the class

```python
class Temperature:
    """Tools for temperatures."""

    @staticmethod
    def to_fahrenheit(celsius):
        return celsius * 9 / 5 + 32


print(Temperature.to_fahrenheit(25))
```

Output:

```text
77.0
```

A static method needs neither `self` nor `cls`. It is an ordinary function kept in the class because it belongs to the topic.

| Kind | First parameter | Use it when |
|---|---|---|
| Method | `self` | It works with one object |
| `@classmethod` | `cls` | It creates objects in another way |
| `@staticmethod` | None | It is a helper that needs neither |

## Common mistakes

- **A list as a class variable.** See the trap above.
- **Changing a shared value with `self.count += 1`.** That creates a separate value on one object.

## Practical applications

Unit constants, automatic sample numbers, and loading objects from different file formats.

## Exercises

**Level 1**

1. Where do you write a class variable, and where an instance variable?
2. What does this print?

```python exercise
class Box:
    size = 1


a = Box()
b = Box()
a.size = 5
print(a.size, b.size)
```

**Level 2**

3. Write a class `Circle` with a class variable `PI = 3.14159` and a method `area`.
4. Add a class method `from_diameter` to `Circle`.

## Challenge

5. Write a class `Specimen` that gives each object a code such as `SP-001`, `SP-002`, and a class method `reset` that starts the numbering again.

## Summary

Instance variables belong to one object, and class variables are shared. Keep lists and dictionaries in `__init__`. Class methods create objects in other ways.

## Further reading

- [The Python Tutorial: Class and Instance Variables](https://docs.python.org/3/tutorial/classes.html#class-and-instance-variables)

[← Previous](02-init-and-methods.md) | [Stage overview](../README.md) | [Next: Special methods →](04-special-methods.md)

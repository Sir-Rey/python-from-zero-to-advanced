# Lesson 7: Polymorphism and abstraction

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/07-polymorphism.ipynb)

## Learning objectives

- Use different objects in the same way.
- Define what a family of classes must be able to do.

## Introduction

These are two long words for simple ideas. You have already used the first one: `len` works on strings, lists and dictionaries.

## The idea in plain English

- **Polymorphism** ("many forms"): the same instruction, with each object responding in its own way. Tell a cow and a hen to speak, and you get different sounds.
- **Abstraction**: caring about **what** something does, not **how**. You press a light switch without thinking about the wiring.

## Why it matters

You can add a new kind of object without changing the code that uses it.

## You already use it

```python
for thing in ["maize", [1, 2, 3], {"a": 1}]:
    print(type(thing).__name__, len(thing))
```

Output:

```text
str 5
list 3
dict 1
```

```python
print(2 + 3)
print("AT" + "GC")
print([1] + [2])
```

Output:

```text
5
ATGC
[1, 2]
```

The same `+` adds numbers, joins text and joins lists.

## Simple example

```python
class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width


class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius**2


plots = [Rectangle(5, 3), Circle(2), Rectangle(4, 4)]
for plot in plots:
    print(f"{type(plot).__name__}: {plot.area():.1f} m2")
print(f"Total: {sum(plot.area() for plot in plots):.1f} m2")
```

Output:

```text
Rectangle: 15.0 m2
Circle: 12.6 m2
Rectangle: 16.0 m2
Total: 43.6 m2
```

The loop doesn't ask what shape each plot is. It only needs each one to have an `area` method.

### Without polymorphism

```python exercise
for plot in plots:
    if plot["shape"] == "rectangle":
        area = plot["length"] * plot["width"]
    elif plot["shape"] == "circle":
        area = 3.14159 * plot["radius"] ** 2
```

Every new shape means finding and changing every chain like this one.

### Add a new shape

```python continue
class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return self.base * self.height / 2


plots.append(Triangle(6, 4))
print(f"Total: {sum(plot.area() for plot in plots):.1f} m2")
```

Output:

```text
Total: 55.6 m2
```

The calculation of the total didn't change. These classes don't share a parent either. Having the right method is enough. Python programmers call this **duck typing**: "if it walks like a duck and quacks like a duck, it's a duck".

## Abstract classes

What if someone forgets to write `area`? The program fails only when that method is called, which may be much later. An **abstract class** lists the methods that every child **must** have:

```python
from abc import ABC, abstractmethod


class DamageModel(ABC):
    """Anything that can estimate bird damage from a list of features."""

    @abstractmethod
    def predict(self, features):
        """Return the estimated damage in percent."""


class AverageModel(DamageModel):
    """Always predicts the same value."""

    def __init__(self, average):
        self.average = average

    def predict(self, features):
        return self.average


print(AverageModel(20).predict([1, 2]))
```

Output:

```text
20
```

`ABC` stands for "abstract base class". `@abstractmethod` marks a method that children must write.

### An abstract class can't be used directly

```python error continue
DamageModel()
```

Output:

```text
TypeError: Can't instantiate abstract class DamageModel without an implementation for abstract method 'predict'
```

### Nor can an incomplete child

```python error continue
class UnfinishedModel(DamageModel):
    def train(self):
        pass


UnfinishedModel()
```

Output:

```text
TypeError: Can't instantiate abstract class UnfinishedModel without an implementation for abstract method 'predict'
```

The mistake is caught at once, with a message that names the missing method.

## More examples

### Swap one model for another

```python continue
class MissingGrainModel(DamageModel):
    """Estimates damage from counts of missing and total grains."""

    def predict(self, features):
        missing, total = features
        return missing / total * 100


def report(model, panicles):
    """Print a prediction for each panicle, using any model."""
    print(type(model).__name__, [round(model.predict(p), 1) for p in panicles])


panicles = [(30, 400), (120, 480)]
report(AverageModel(20), panicles)
report(MissingGrainModel(), panicles)
```

Output:

```text
AverageModel [20, 20]
MissingGrainModel [7.5, 25.0]
```

`report` works with both models, and with any you write later. Scikit-learn is designed this way: every model has `fit` and `predict`, so you can compare models by changing one line.

### Different ways to save

```python
import json


class TextReport:
    def render(self, results):
        return "\n".join(f"{name}: {value}" for name, value in results.items())


class CsvReport:
    def render(self, results):
        return "\n".join(["name,value"] + [f"{n},{v}" for n, v in results.items()])


class JsonReport:
    def render(self, results):
        return json.dumps(results)


results = {"mean": 4.2, "plots": 24}
for report_type in [TextReport(), CsvReport(), JsonReport()]:
    print(report_type.render(results))
    print("--")
```

Output:

```text
mean: 4.2
plots: 24
--
name,value
mean,4.2
plots,24
--
{"mean": 4.2, "plots": 24}
--
```

### Shared steps in the parent

```python
from abc import ABC, abstractmethod


class Analysis(ABC):
    """Cleans the data, then lets the child do the calculation."""

    def run(self, values):
        valid = [value for value in values if value is not None]
        return self.calculate(valid)

    @abstractmethod
    def calculate(self, values):
        """Return the result for a clean list."""


class Mean(Analysis):
    def calculate(self, values):
        return sum(values) / len(values)


class Range(Analysis):
    def calculate(self, values):
        return max(values) - min(values)


data = [4, None, 6, 11]
print(Mean().run(data), Range().run(data))
```

Output:

```text
7.0 7
```

The cleaning is written once. Each child fills in only its own step.

## Common mistakes

- **Checking types with long `if` chains.** Give each class the same method instead.
- **Abstract classes everywhere.** With one or two small classes, duck typing is enough.
- **The same method name with different meanings.** If `area` returns hectares in one class and square metres in another, the total is nonsense.

> **Coming from R?** Generic functions such as `summary()`, which behave differently for each class, are polymorphism.

## Practical applications

Comparing models, supporting several file formats and reading from different instruments.

## Exercises

**Level 1**

1. Give two built-in examples of polymorphism.
2. What happens if you try to create an object from an abstract class?

**Level 2**

3. Write the classes `Maize` and `Rice`, each with `water_needed(area_m2)`. Use 5 litres per square metre for maize and 10 for rice. Loop over both and print the result for 20 square metres.
4. Make an abstract class `Crop` that requires `water_needed`, and make both classes inherit from it.

## Challenge

5. Design an abstract class `Filter` with a method `keep(value)`. Write `AboveFilter(limit)` and `NotMissingFilter()`. Then write a function that applies a **list** of filters to some data.

## Summary

With polymorphism, different objects answer the same call. Abstract classes state what children must provide.

## Further reading

- [abc: Abstract Base Classes](https://docs.python.org/3/library/abc.html)

[← Previous](06-inheritance.md) | [Stage overview](../README.md) | [Next: Composition and dataclasses →](08-composition-and-dataclasses.md)

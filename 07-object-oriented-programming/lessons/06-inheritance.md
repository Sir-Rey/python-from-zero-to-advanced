# Lesson 6: Inheritance and custom exceptions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/06-inheritance.ipynb)

## Learning objectives

- Build a class from another class.
- Extend a method with `super()`.
- Create your own exceptions.

## Introduction

A temperature sensor and a rain gauge are both sensors. Both have a location and store readings. Writing that code twice would be wasteful. **Inheritance** lets one class start from another.

## The idea in plain English

"A maize plant **is a** plant." Everything true of plants is true of maize, and maize has some extras. The general class is the **parent**, and the specific one is the **child**.

## Why it matters

Shared code is written once. It is also how you use many libraries: in PyTorch, your network is a child of `nn.Module`.

## Syntax

```text
class Child(Parent):
    extra or changed methods
```

## Simple example

```python
class Sensor:
    """Any sensor that stores readings."""

    def __init__(self, location):
        self.location = location
        self.readings = []

    def record(self, value):
        self.readings.append(value)

    def describe(self):
        return f"{self.location}: {len(self.readings)} readings"


class TemperatureSensor(Sensor):
    """A sensor that measures temperature in Celsius."""

    def hottest(self):
        return max(self.readings)


sensor = TemperatureSensor("Greenhouse")
sensor.record(24)
sensor.record(31)
print(sensor.describe())
print(sensor.hottest())
```

Output:

```text
Greenhouse: 2 readings
31
```

**Line by line:** `TemperatureSensor(Sensor)` means "start with everything in `Sensor`". It has no `__init__` or `record` of its own, so it uses the parent's. It adds `hottest`.

### Is it a sensor?

```python continue
print(isinstance(sensor, TemperatureSensor))
print(isinstance(sensor, Sensor))
print(isinstance(Sensor("Field"), TemperatureSensor))
```

Output:

```text
True
True
False
```

A temperature sensor is a sensor, but not every sensor is a temperature sensor.

## More examples

### Replace a method

```python continue
class RainGauge(Sensor):
    """A sensor that measures rain in millimetres."""

    def describe(self):
        return f"{self.location}: {sum(self.readings)} mm of rain"


gauge = RainGauge("Field 2")
gauge.record(12)
gauge.record(5)
print(gauge.describe())
```

Output:

```text
Field 2: 17 mm of rain
```

The child's version is used in place of the parent's. This is called **overriding**.

### Extend a method with super()

`super()` means "my parent". Use it to add to a method without rewriting it:

```python continue
class CheckedSensor(Sensor):
    """A sensor that refuses impossible readings."""

    def __init__(self, location, low, high):
        super().__init__(location)
        self.low = low
        self.high = high

    def record(self, value):
        if not self.low <= value <= self.high:
            raise ValueError(f"{value} is outside {self.low} to {self.high}")
        super().record(value)


moisture = CheckedSensor("Field 3", 0, 100)
moisture.record(35)
try:
    moisture.record(135)
except ValueError as error:
    print("Refused:", error)
print(moisture.readings)
```

Output:

```text
Refused: 135 is outside 0 to 100
[35]
```

`super().__init__(location)` lets the parent do its setup first. `super().record(value)` stores the reading in the normal way, after our check.

### Forgetting super().\_\_init\_\_()

```python error continue
class BrokenSensor(Sensor):
    def __init__(self, unit):
        self.unit = unit


BrokenSensor("mm").record(5)
```

Output:

```text
AttributeError: 'BrokenSensor' object has no attribute 'readings'
```

The parent's setup never ran, so there is no `readings` list.

### Three levels

```python
class Plant:
    def kingdom(self):
        return "Plantae"


class Grass(Plant):
    def family(self):
        return "Poaceae"


class Sorghum(Grass):
    def species(self):
        return "Sorghum bicolor"


plant = Sorghum()
print(plant.kingdom(), plant.family(), plant.species())
```

Output:

```text
Plantae Poaceae Sorghum bicolor
```

Python looks in `Sorghum` first, then `Grass`, then `Plant`. Two or three levels are plenty.

## Custom exceptions

Python's exceptions are classes too. You can make your own by inheriting from `Exception`, and the body can be just a docstring:

```python
class TrialError(Exception):
    """Any problem with trial data."""


class MissingPlotError(TrialError):
    """A plot could not be found."""


class BadYieldError(TrialError):
    """A yield is impossible."""


def get_yield(yields, plot):
    if plot not in yields:
        raise MissingPlotError(f"no plot called {plot}")
    if yields[plot] < 0:
        raise BadYieldError(f"plot {plot} has yield {yields[plot]}")
    return yields[plot]


yields = {"A1": 4.2, "A2": -99}
for plot in ["A1", "A2", "B7"]:
    try:
        print(get_yield(yields, plot))
    except TrialError as error:
        print(type(error).__name__, "-", error)
```

Output:

```text
4.2
BadYieldError - plot A2 has yield -99
MissingPlotError - no plot called B7
```

Because both are children of `TrialError`, one `except` catches them all. You can still catch just one:

```python continue
try:
    get_yield(yields, "B7")
except MissingPlotError:
    print("Plot not found, so using the block mean")
```

Output:

```text
Plot not found, so using the block mean
```

### Built-in exceptions form a family

```python
print(issubclass(FileNotFoundError, OSError))
print(issubclass(KeyError, LookupError))
print(issubclass(ValueError, Exception))
```

Output:

```text
True
True
True
```

`issubclass` asks whether one class inherits from another. This is why `except Exception` catches almost everything.

> **Coming from R?** S3 classes do this with a vector such as `c("child", "parent")`, and `NextMethod()` plays the part of `super()`.

## Common mistakes

- **Forgetting `super().__init__()`** when the child has its own `__init__`.
- **Inheriting just to borrow code.** If "X **is a** Y" sounds wrong, don't. A field isn't a kind of list, even if it contains plots. Lesson 8 shows the alternative.

## Practical applications

Families of instruments, custom errors for your own package, and neural networks.

## Exercises

**Level 1**

1. In `class B(A):`, which is the parent?
2. What does `super()` refer to?

**Level 2**

3. Write a class `Animal` with a name and a method `speak` that returns "...". Make `Cow` and `Hen`, which override `speak`.
4. Write a custom exception `NegativeHeightError` and a function `check_height` that raises it.

## Challenge

5. Write `Account` with a balance, `deposit` and `withdraw`. Withdrawing too much raises a custom `InsufficientFundsError`. Then write `SavingsAccount`, which adds an interest rate and a method `add_interest` that uses `deposit`.

## Summary

A child class starts with everything its parent has. Override to replace, and use `super()` to extend. Inherit from `Exception` to make your own errors.

## Further reading

- [The Python Tutorial: Inheritance](https://docs.python.org/3/tutorial/classes.html#inheritance)
- [The Python Tutorial: User-defined Exceptions](https://docs.python.org/3/tutorial/errors.html#user-defined-exceptions)

[← Previous](05-encapsulation.md) | [Stage overview](../README.md) | [Next: Polymorphism →](07-polymorphism.md)

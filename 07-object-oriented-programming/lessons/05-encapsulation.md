# Lesson 5: Encapsulation and properties

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/05-encapsulation.ipynb)

## Learning objectives

- Explain what encapsulation is for.
- Use `_name` for internal details.
- Check values with a property.

## Introduction

If anyone can set `plot.length_m = -5`, your object can end up in an impossible state. How do you prevent that and keep the code simple?

## The idea in plain English

You drive a car with a wheel and pedals. You don't reach into the engine. **Encapsulation** means offering a few safe controls and keeping the workings inside.

## Why it matters

An object that checks its own values can be trusted everywhere else in the program.

## The problem

```python
class Plot:
    def __init__(self, length_m, width_m):
        self.length_m = length_m
        self.width_m = width_m

    def area(self):
        return self.length_m * self.width_m


plot = Plot(5, 3)
plot.length_m = -5
print(plot.area())
```

Output:

```text
-15
```

A plot of minus 15 square metres, and not a word of complaint.

## The underscore convention

A name starting with one underscore means "internal: please don't touch".

```python
class SeedStore:
    def __init__(self):
        self._stock = {}

    def add(self, crop, kg):
        if kg <= 0:
            raise ValueError("kg must be above 0")
        self._stock[crop] = self._stock.get(crop, 0) + kg

    def amount(self, crop):
        return self._stock.get(crop, 0)


store = SeedStore()
store.add("maize", 20)
store.add("maize", 5)
print(store.amount("maize"), store.amount("rice"))
```

Output:

```text
25 0
```

Python doesn't lock `_stock`. It is an agreement between programmers. The safe controls are `add` and `amount`.

## Properties

A **property** looks like an attribute but runs a method. Use `@property` as a recipe, like `@classmethod`.

### A calculated value

```python
class Plot:
    def __init__(self, length_m, width_m):
        self.length_m = length_m
        self.width_m = width_m

    @property
    def area_m2(self):
        return self.length_m * self.width_m


plot = Plot(5, 3)
print(plot.area_m2)
plot.length_m = 10
print(plot.area_m2)
```

Output:

```text
15
30
```

There are no brackets after `area_m2`. It is worked out fresh each time, so it can never be out of date.

### It is read-only

```python error continue
plot.area_m2 = 99
```

Output:

```text
AttributeError: property 'area_m2' of 'Plot' object has no setter
```

### Check values when they are set

```python
class Plot:
    def __init__(self, length_m):
        self.length_m = length_m

    @property
    def length_m(self):
        return self._length_m

    @length_m.setter
    def length_m(self, value):
        if value <= 0:
            raise ValueError(f"length must be above 0, got {value}")
        self._length_m = value


plot = Plot(5)
plot.length_m = 8
print(plot.length_m)
```

Output:

```text
8
```

**Line by line:** the first `length_m` method runs when you **read** the value. The one marked `@length_m.setter` runs when you **set** it, and checks it first. The real value is kept in `_length_m`. Even `__init__` goes through the setter.

### Bad values are refused everywhere

```python continue
for value in [-5, 0, 12]:
    try:
        plot.length_m = value
        print("Set to", plot.length_m)
    except ValueError as error:
        print("Refused:", error)
```

Output:

```text
Refused: length must be above 0, got -5
Refused: length must be above 0, got 0
Set to 12
```

```python error continue
Plot(-1)
```

Output:

```text
ValueError: length must be above 0, got -1
```

## More examples

### One fact, two units

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def fahrenheit(self):
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        self.celsius = (value - 32) * 5 / 9


temperature = Temperature(25)
print(temperature.fahrenheit)
temperature.fahrenheit = 212
print(temperature.celsius)
```

Output:

```text
77.0
100.0
```

Only Celsius is stored, so the two can never disagree.

### Clean text as it arrives

```python
class Sample:
    def __init__(self, site):
        self.site = site

    @property
    def site(self):
        return self._site

    @site.setter
    def site(self, text):
        self._site = text.strip().title()


sample = Sample("  north FIELD ")
print(repr(sample.site))
```

Output:

```text
'North Field'
```

### Hand out a copy

```python
class Sensor:
    def __init__(self):
        self._readings = []

    def record(self, value):
        if not -50 <= value <= 60:
            raise ValueError(f"impossible temperature {value}")
        self._readings.append(value)

    @property
    def readings(self):
        return self._readings.copy()


sensor = Sensor()
sensor.record(24)
sensor.readings.append(999)
print(sensor.readings)
```

Output:

```text
[24]
```

The 999 was added to a copy, so the real readings are safe.

### Start simple

```python
class Crop:
    def __init__(self, name):
        self.name = name


print(Crop("maize").name)
```

Output:

```text
maize
```

A plain attribute is fine when there's nothing to check. You can turn it into a property later, and code that uses `crop.name` won't need to change.

> **Coming from R?** Properties match the `active` fields of R6 classes, and underscore names match its `private` section.

## Common mistakes

- **Using the same name inside.** If the getter returns `self.length_m` instead of `self._length_m`, it calls itself until Python raises a `RecursionError`.
- **A property for everything.** Add one only when you need a check or a calculation.
- **Slow properties.** People expect an attribute to be instant. Use a method for heavy work.

## Practical applications

Percentages that stay between 0 and 100, and calibrated instruments that refuse impossible readings.

## Exercises

**Level 1**

1. What does a single underscore at the start of a name mean?
2. How do you read a property called `area`: `x.area` or `x.area()`?

**Level 2**

3. Write a class `Soil` with a `ph` property that accepts only 0 to 14.
4. Add a read-only property `kind` that gives "acidic", "neutral" or "alkaline".

## Challenge

5. Write a class `Germination` with `planted` and `germinated`. It must never allow `germinated` to be above `planted`, even when either is changed later. Add a read-only `percent`.

## Summary

Keep the workings inside, and offer safe controls. Use properties to calculate or check values.

## Further reading

- [property](https://docs.python.org/3/library/functions.html#property)

[← Previous](04-special-methods.md) | [Stage overview](../README.md) | [Next: Inheritance →](06-inheritance.md)

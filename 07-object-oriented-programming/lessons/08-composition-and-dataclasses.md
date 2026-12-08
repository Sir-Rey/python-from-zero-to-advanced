# Lesson 8: Composition and dataclasses

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/07-object-oriented-programming/08-composition-and-dataclasses.ipynb)

## Learning objectives

- Build objects out of other objects.
- Choose between inheritance and composition.
- Write simple classes quickly with `@dataclass`.

## Introduction

A field isn't a kind of plot. It **has** plots. Building a class from other objects is called **composition**, and it is often a better choice than inheritance.

## The idea in plain English

- Inheritance: a tractor **is a** vehicle.
- Composition: a tractor **has an** engine.

## Why it matters

Composition keeps each class small. You can test or replace one part without touching the rest.

## Composition

```python
class Plot:
    def __init__(self, name, yield_t_ha):
        self.name = name
        self.yield_t_ha = yield_t_ha


class Field:
    """A field made up of plots."""

    def __init__(self, name):
        self.name = name
        self.plots = []

    def add(self, plot):
        self.plots.append(plot)

    def mean_yield(self):
        return sum(plot.yield_t_ha for plot in self.plots) / len(self.plots)

    def best_plot(self):
        return max(self.plots, key=lambda plot: plot.yield_t_ha)


field = Field("North")
field.add(Plot("N1", 4.2))
field.add(Plot("N2", 5.0))
print(f"{field.name}: {field.mean_yield():.2f} t/ha")
print(field.best_plot().name)
```

Output:

```text
North: 4.60 t/ha
N2
```

`Field` doesn't know how a plot works inside. It only uses its `name` and `yield_t_ha`.

### A level above

```python continue
class Farm:
    """A farm made up of fields."""

    def __init__(self, fields):
        self.fields = fields

    def report(self):
        for field in self.fields:
            print(f"{field.name}: {len(field.plots)} plots, mean {field.mean_yield():.2f}")


south = Field("South")
south.add(Plot("S1", 3.0))
Farm([field, south]).report()
```

Output:

```text
North: 2 plots, mean 4.60
South: 1 plots, mean 3.00
```

### Parts you can swap

```python
class DripSystem:
    def water(self, litres):
        return f"dripping {litres} L slowly"


class Sprinkler:
    def water(self, litres):
        return f"spraying {litres} L"


class Greenhouse:
    def __init__(self, irrigation):
        self.irrigation = irrigation

    def morning(self):
        print("Morning:", self.irrigation.water(50))


greenhouse = Greenhouse(Sprinkler())
greenhouse.morning()
greenhouse.irrigation = DripSystem()
greenhouse.morning()
```

Output:

```text
Morning: spraying 50 L
Morning: dripping 50 L slowly
```

With inheritance, you would need a `SprinklerGreenhouse` and a `DripGreenhouse`. With composition, you just change a part.

## Dataclasses

Many classes mostly hold data, and writing `__init__`, `__repr__` and `__eq__` by hand each time is dull. `@dataclass` writes them for you:

```python
from dataclasses import dataclass


@dataclass
class Plot:
    """One plot in a field trial."""

    name: str
    variety: str
    yield_t_ha: float


plot = Plot("A1", "B", 4.2)
print(plot)
print(plot.variety)
print(plot == Plot("A1", "B", 4.2))
```

Output:

```text
Plot(name='A1', variety='B', yield_t_ha=4.2)
B
True
```

**Line by line:** each line in the class gives an attribute and its type. These **type hints** are required here, but Python doesn't enforce them. They tell the reader what to expect. `@dataclass` then creates `__init__`, a helpful `__repr__`, and `==`.

### Defaults and methods

```python
from dataclasses import dataclass


@dataclass
class Plot:
    name: str
    length_m: float
    width_m: float = 3.0

    def area(self):
        return self.length_m * self.width_m


print(Plot("A1", 5).area())
print(Plot("A2", 5, 4).area())
```

Output:

```text
15.0
20
```

### Lists need default\_factory

```python
from dataclasses import dataclass, field


@dataclass
class Sensor:
    location: str
    readings: list = field(default_factory=list)


north = Sensor("North")
south = Sensor("South")
north.readings.append(21)
print(north)
print(south)
```

Output:

```text
Sensor(location='North', readings=[21])
Sensor(location='South', readings=[])
```

`default_factory=list` means "make a new empty list for each object". Dataclasses refuse `readings: list = []`, which protects you from the shared list trap.

### Check values after creation

```python
from dataclasses import dataclass


@dataclass
class Sample:
    name: str
    ph: float

    def __post_init__(self):
        if not 0 <= self.ph <= 14:
            raise ValueError(f"pH must be from 0 to 14, got {self.ph}")


print(Sample("S1", 6.4))
try:
    Sample("S2", 64)
except ValueError as error:
    print("Refused:", error)
```

Output:

```text
Sample(name='S1', ph=6.4)
Refused: pH must be from 0 to 14, got 64
```

`__post_init__` runs straight after the automatic `__init__`.

### Values that can't change

```python error
from dataclasses import dataclass


@dataclass(frozen=True)
class Location:
    latitude: float
    longitude: float


place = Location(9.4, -0.85)
print(place.latitude)
place.latitude = 0
```

Output:

```text
9.4
dataclasses.FrozenInstanceError: cannot assign to field 'latitude'
```

`frozen=True` makes it fixed, like a tuple with names.

### Sort, and convert to a dictionary

```python
from dataclasses import asdict, dataclass


@dataclass
class Plot:
    name: str
    yield_t_ha: float


plots = [Plot("A1", 4.2), Plot("A2", 5.0), Plot("A3", 3.6)]
ranked = sorted(plots, key=lambda plot: plot.yield_t_ha, reverse=True)
print([plot.name for plot in ranked])
print(asdict(ranked[0]))
```

Output:

```text
['A2', 'A1', 'A3']
{'name': 'A2', 'yield_t_ha': 5.0}
```

`asdict` is useful for saving objects as JSON or CSV.

### Load a CSV into dataclasses

This uses the course's [simulated sorghum trial](../../datasets/README.md). Download it first:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import csv
from dataclasses import dataclass


@dataclass
class TrialPlot:
    plot: int
    variety: str
    protection: str
    yield_t_ha: float


plots = []
with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    for row in csv.DictReader(file):
        if row["yield_t_ha"] != "":
            plots.append(
                TrialPlot(int(row["plot"]), row["variety"], row["protection"], float(row["yield_t_ha"]))
            )

print(len(plots), "plots")
print(plots[0])
print(max(plots, key=lambda plot: plot.yield_t_ha))
```

Output:

```text
23 plots
TrialPlot(plot=1, variety='A', protection='none', yield_t_ha=2.9)
TrialPlot(plot=24, variety='C', protection='net', yield_t_ha=4.7)
```

## Which should I use?

| Need | Choose |
|---|---|
| Something quick, with a few values | Dictionary |
| Records with fixed fields | Dataclass |
| Rules, changing state and several methods | Normal class |
| X **is a** Y | Inheritance |
| X **has a** Y | Composition |

> **Coming from R?** A dataclass is like a list with fixed names and a constructor. Composition is a list that contains other objects.

## Common mistakes

- **Leaving out the type hint.** `name = ""` without `: str` becomes a shared class variable.
- **Putting a field without a default after one that has a default.** As with functions, defaults come last.
- **Deep family trees of classes.** Try composition first.

## Practical applications

Trial records, the settings of an experiment, and image annotations such as `Box(x, y, width, height, label)`.

## Exercises

**Level 1**

1. Is or has? (a) greenhouse and sensor, (b) sorghum and cereal, (c) trial and plot.
2. Name two methods that `@dataclass` writes for you.

**Level 2**

3. Write a dataclass `Bird` with a species and a count (default 1). Create two birds and print them.
4. Write a class `Survey` that has a list of `Bird` objects, and a method `total()`.

## Challenge

5. Write a dataclass `Box` with `x`, `y`, `width`, `height` and `label`. Add an `area` method and a `contains(px, py)` method. Then write a class `ImageLabels` with a file name and a list of boxes. It should count the boxes for each label. This is how object detection labels are organised.

## Summary

Prefer "has a" over "is a" when both could work. Use dataclasses for records.

## Further reading

- [dataclasses](https://docs.python.org/3/library/dataclasses.html)

[← Previous](07-polymorphism.md) | [Stage overview](../README.md) | [Next: Stage 07 assessment →](../assessment.md)

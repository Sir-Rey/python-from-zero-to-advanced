# Lesson 8: Type hints and enumerations

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/08-type-hints-and-enums.ipynb)

## Learning objectives

- Add type hints to functions.
- Let VS Code find type mistakes.
- Use an `Enum` for a fixed set of choices.

## Introduction

What does `def analyse(data, mode)` expect? A list? A file name? And which modes exist? Type hints and enumerations answer such questions in the code itself.

## The idea in plain English

A **type hint** is a label on a storage box. It says what belongs inside. Python doesn't check the label, but people and tools read it.

An **enumeration** (enum) is a multiple-choice question: only the listed answers exist.

## Why it matters

Hints help your editor suggest methods and spot mistakes before you run anything. Professional code uses them widely.

## Type hints

```python
def yield_t_per_ha(grain_kg: float, area_m2: float) -> float:
    """Return the yield in tonnes per hectare."""
    return (grain_kg / 1000) / (area_m2 / 10_000)


print(round(yield_t_per_ha(6.3, 15), 2))
```

Output:

```text
4.2
```

`name: type` labels a parameter, and `-> type` labels the result. These labels are called **annotations**.

### Python doesn't enforce them

```python
def double(n: int) -> int:
    return n * 2


print(double("ha"))
```

Output:

```text
haha
```

No error. A **type checker** would warn you. In VS Code, open Settings, search for **type checking mode** and choose **basic**. The mistake is then underlined as you type.

### Containers

```python
def mean(values: list[float]) -> float:
    return sum(values) / len(values)


def best(yields: dict[str, float]) -> tuple[str, float]:
    name = max(yields, key=lambda variety: yields[variety])
    return name, yields[name]


print(mean([4, 6]), best({"A": 4.2, "C": 5.0}))
```

Output:

```text
5.0 ('C', 5.0)
```

`list[float]` means "a list of floats", and `dict[str, float]` means "text keys and float values".

### This or that

```python
def to_float(text: str) -> float | None:
    """Return a number, or None if that isn't possible."""
    try:
        return float(text)
    except ValueError:
        return None


print(to_float("4.2"), to_float("n/a"))
```

Output:

```text
4.2 None
```

`float | None` warns the caller that they must handle `None`.

### Accept anything you can loop over

```python
from collections.abc import Callable, Iterable


def total(values: Iterable[float]) -> float:
    return sum(values)


def apply(function: Callable[[float], float], value: float) -> float:
    return function(value)


print(total([1, 2]), total((3, 4)), total(n for n in range(4)))
print(apply(abs, -5))
```

Output:

```text
3 7 6
5
```

`Callable[[float], float]` is a function that takes a float and returns one.

### A name for a long type

```python
type PlotYields = dict[str, list[float]]


def count_values(yields: PlotYields) -> int:
    return sum(len(values) for values in yields.values())


print(count_values({"A": [4.2, 4.6], "B": [3.6]}))
```

Output:

```text
3
```

The `type` statement needs Python 3.12 or later.

## Enumerations

### The problem with plain text

```python
protection = "nett"
if protection == "net":
    print("protected")
else:
    print("not protected")
```

Output:

```text
not protected
```

A spelling mistake silently gave the wrong answer.

### The solution

```python
from enum import Enum


class Protection(Enum):
    NONE = "none"
    NET = "net"
    GUARD = "guard"


choice = Protection.NET
print(choice == Protection.NET)
print(choice.name, choice.value)
```

Output:

```text
True
NET net
```

### Mistakes are caught

```python error continue
Protection.NETT
```

Output:

```text
AttributeError: type object 'Protection' has no attribute 'NETT'. Did you mean: 'NET'?
```

### Text from a file

```python continue
print(Protection("net"))
try:
    Protection("nett")
except ValueError as error:
    print(error)
```

Output:

```text
Protection.NET
'nett' is not a valid Protection
```

### List all the choices

```python continue
for option in Protection:
    print(option.value)
```

Output:

```text
none
net
guard
```

### Ordered levels

```python
from enum import IntEnum


class Severity(IntEnum):
    LOW = 1
    MEDIUM = 2
    HIGH = 3


reports = [Severity.HIGH, Severity.LOW, Severity.MEDIUM]
print(max(reports).name)
print([report.name for report in sorted(reports)])
print(Severity.HIGH > Severity.LOW)
```

Output:

```text
HIGH
['LOW', 'MEDIUM', 'HIGH']
True
```

### Choose with match

```python continue
def advice(severity: Severity) -> str:
    match severity:
        case Severity.LOW:
            return "keep watching"
        case Severity.MEDIUM:
            return "put up nets"
        case _:
            return "harvest early"


print(advice(Severity.MEDIUM), "/", advice(Severity.HIGH))
```

Output:

```text
put up nets / harvest early
```

`match` compares a value with several cases. `_` means "anything else".

### Together in a dataclass

```python continue
from dataclasses import dataclass


@dataclass
class Report:
    plot: str
    severity: Severity
    note: str | None = None


print(Report("A1", Severity.LOW))
```

Output:

```text
Report(plot='A1', severity=<Severity.LOW: 1>, note=None)
```

> **Coming from R?** An enum is like a factor with fixed levels, and `IntEnum` is like an ordered factor.

## Common mistakes

- **Believing hints are checked when the program runs.** For data from outside, you still need real checks.
- **Comparing an enum with its text.** `Protection.NET == "net"` is `False`. Compare enum with enum, or use `.value`.

## Practical applications

Categories in image labels, treatment codes, and functions that other people will use.

## Exercises

**Level 1**

1. What does `-> list[str]` promise?
2. Will Python stop you from calling `double("ha")` when the hint says `int`?

**Level 2**

3. Add type hints to `def longest(words): return max(words, key=len)`.
4. Make an enum `GrowthStage` with the members SEEDLING, VEGETATIVE, FLOWERING and MATURE. Print them all.

## Challenge

5. Write a function that takes rows such as `{"plot": "1", "protection": "net"}` and returns a list of dataclass objects containing `Protection` values. Collect the rows with unknown values separately.

## Summary

Type hints document what code expects, and tools can check them. Enums replace error-prone text with a fixed set of choices.

## Further reading

- [typing](https://docs.python.org/3/library/typing.html)
- [Enum HOWTO](https://docs.python.org/3/howto/enum.html)

[← Previous](07-context-managers.md) | [Stage overview](../README.md) | [Next: Regular expressions →](09-regular-expressions.md)

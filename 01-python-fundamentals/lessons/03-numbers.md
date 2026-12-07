# Lesson 3: Numbers and arithmetic

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/03-numbers.ipynb)

## Learning objectives

- Use Python's arithmetic operators.
- Control the order of a calculation.
- Explain why `0.1 + 0.2` looks odd.

## Introduction

Python is an excellent calculator. It has two everyday kinds of number: whole numbers (`int`) and numbers with a decimal point (`float`).

## The idea in plain English

An **operator** is a symbol that does something to values. In `6 + 2`, the operator is `+`.

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `+` `-` `*` | Add, subtract, multiply | `6 * 2` | `12` |
| `/` | Divide, always giving a `float` | `6 / 2` | `3.0` |
| `//` | Divide and round down | `17 // 5` | `3` |
| `%` | Remainder after dividing | `17 % 5` | `2` |
| `**` | Power | `3 ** 2` | `9` |

## Why it matters

Unit conversions, averages and growth rates are all arithmetic. A misplaced bracket gives a wrong answer with no error message.

## Simple examples

17 seedlings are packed into trays of 5:

```python
seedlings = 17
tray_size = 5

print(seedlings // tray_size)
print(seedlings % tray_size)
```

Output:

```text
3
2
```

**Line by line:** the first two lines store the numbers. `//` gives the full trays (3). `%` gives the seedlings left over (2).

### Order of calculation

Powers come first, then multiplication and division, then addition and subtraction. Brackets override everything.

```python
print(10 + 20 / 2)
print((10 + 20) / 2)
```

Output:

```text
20.0
15.0
```

Only the second is the average of 10 and 20. If in doubt, add brackets.

### Useful tools

```python
import math

print(round(3.14159, 2))
print(abs(-7))
print(math.sqrt(49))
```

Output:

```text
3.14
7
7.0
```

**Line by line:** `import math` loads an extra toolbox that comes with Python (Stage 04 explains importing). `round` keeps 2 decimal places. `abs` removes the minus sign. `math.sqrt` means "the square-root tool from the `math` toolbox".

## Decimal numbers are approximate

```python
print(0.1 + 0.2)
```

Output:

```text
0.30000000000000004
```

This isn't a bug. Computers store decimals in binary, where 0.1 can't be written exactly, just as 1/3 can't be written exactly as 0.333. The error is tiny, but Lesson 7 shows why it matters when you compare numbers.

> **Coming from R?** `%%` becomes `%`, `%/%` becomes `//`, and `^` becomes `**`. Careful: `^` exists in Python but does something else. R has the same decimal approximation and simply shows fewer digits.

## Common mistakes

- Writing `1,000`. Use `1000` or `1_000`.
- Using `^` for powers.
- Dividing by zero, which gives a `ZeroDivisionError`.
- Surprise at `round(2.5)` giving `2`. Python rounds exact halves to the nearest **even** number, as R does.

## Practical applications

```python
grain_kg = 6.3
area_m2 = 15

tonnes = grain_kg / 1000
hectares = area_m2 / 10_000
print(round(tonnes / hectares, 2))
```

Output:

```text
4.2
```

The plot yielded 4.2 tonnes per hectare. Small named steps are easier to check than one long formula.

## Exercises

**Level 1**

1. Predict: `7 / 2`, `7 // 2`, `7 % 2`, `2 ** 3`.
2. Fix this so it gives the average of three heights: `120 + 130 + 140 / 3`

**Level 2**

3. Convert 98.6 degrees Fahrenheit to Celsius. Subtract 32, then multiply by 5/9. Round to 1 decimal place.
4. A watering system runs for 135 minutes. Print the full hours and the leftover minutes.

## Challenge

5. A plant grew from 12 cm to 30 cm in 9 days. Print its growth per day, and its growth as a percentage of the starting height.

## Summary

`/` always gives a float. `//` and `%` give the whole part and the remainder. Use brackets freely, and remember that decimals are approximate.

## Further reading

- [The Python Tutorial: Floating-Point Arithmetic: Issues and Limitations](https://docs.python.org/3/tutorial/floatingpoint.html)
- [The math module](https://docs.python.org/3/library/math.html)

[← Previous](02-variables.md) | [Stage overview](../README.md) | [Next: Strings →](04-strings.md)

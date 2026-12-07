# Project 2: Temperature converter

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/02-temperature-converter.ipynb)

## Problem statement

Weather stations, lab freezers and scientific papers use different temperature scales. Build a converter between Celsius (C), Fahrenheit (F) and Kelvin (K), and print a conversion table.

## Learning objectives

- Reduce repeated work by converting through a common unit.
- Print an aligned table.

## Required concepts

Arithmetic and f-strings (Stage 01), loops (Stage 02), functions and default arguments (Stage 04).

## Requirements

1. `to_celsius(value, unit)` converts from C, F or K to Celsius.
2. `from_celsius(celsius, unit)` converts from Celsius to C, F or K.
3. `convert(value, from_unit, to_unit)` uses the other two.
4. `print_table(start, stop, step=10)` prints Celsius, Fahrenheit and Kelvin, with 1 decimal place. `stop` is included.

| From | To Celsius |
|---|---|
| Fahrenheit | (F - 32) x 5 / 9 |
| Kelvin | K - 273.15 |

## Step-by-step guidance

1. Write `to_celsius`, then work out the reverse formulas for `from_celsius`.
2. Write `convert` in one or two lines. Going through Celsius means you don't need a separate formula for every pair.
3. Print one table row, then put it in a loop. `range` leaves out the end, so how do you include `stop`?

## Expected output

For `print_table(0, 30)`:

```text
     C       F       K
   0.0    32.0   273.1
  10.0    50.0   283.1
  20.0    68.0   293.1
  30.0    86.0   303.1
```

You may be surprised to see 273.1 and not 273.2. Computers can't store 273.15 exactly, and the stored value is a tiny bit smaller.

## Your program

```python exercise
def to_celsius(value, unit):
    """Convert a temperature in C, F or K to Celsius."""
    # Replace this line with your code
    return None
```

## Testing

Decimals are approximate, so the tests use `math.isclose`.

```python exercise
import math

assert math.isclose(convert(100, "C", "F"), 212)
assert math.isclose(convert(32, "F", "C"), 0, abs_tol=0.000001)
assert math.isclose(convert(0, "C", "K"), 273.15)
assert math.isclose(convert(-40, "F", "C"), -40)
assert math.isclose(convert(50, "F", "F"), 50)
print("All tests passed")
```

`abs_tol` sets how big a difference is allowed. It is needed when comparing with zero.

## Extension challenges

- Return `None` for temperatures below absolute zero (-273.15 C).
- Accept small letters and full names, such as `"celsius"`.
- Mark table rows above 35 C with "heat stress".

[← Previous project](01-calculator.md) | [All projects](../README.md) | [Next project →](03-guessing-game.md)

# Lesson 8: Logical operators

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/08-logical-operators.ipynb)

## Learning objectives

- Combine conditions with `and`, `or` and `not`.
- Check whether a value lies in a range.
- Avoid the classic `or` mistake.

## Introduction

Real questions often have several parts. Irrigate if the soil is dry **and** no rain is forecast. Inspect a plant if it has spots **or** is wilting.

## The idea in plain English

- `and`: **both** must be true.
- `or`: **at least one** must be true.
- `not`: turns the answer around.

| A | B | `A and B` | `A or B` |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

## Why it matters

Swap `and` and `or` by accident, and your program runs happily while selecting the wrong plants.

## Simple examples

```python
soil_is_dry = True
rain_expected = False

print(soil_is_dry and rain_expected)
print(soil_is_dry or rain_expected)
print(soil_is_dry and not rain_expected)
```

Output:

```text
False
True
True
```

**Line by line:** `and` needs both, and rain isn't expected, so `False`. `or` needs only one. In the last line, `not rain_expected` is `True`, so both sides are true: time to irrigate.

### Checking a range

```python
ph = 6.4
print(ph >= 6.0 and ph <= 7.0)
print(6.0 <= ph <= 7.0)
```

Output:

```text
True
True
```

Both lines ask the same question. The second is shorter and reads like mathematics.

### Order

Python handles `not` first, then `and`, then `or`. Brackets make your meaning clear:

```python
has_spots = True
is_wilting = False
is_tagged = False

print(has_spots or is_wilting and is_tagged)
print((has_spots or is_wilting) and is_tagged)
```

Output:

```text
True
False
```

> **Coming from R?** Use `and`, `or` and `not` where R uses `&&`, `||` and `!`. R has no chained form like `6 <= ph <= 7`.

## Common mistakes

The classic one:

```python
crop = "rice"
print(bool(crop == "maize" or "sorghum"))
print(crop == "maize" or crop == "sorghum")
```

Output:

```text
True
False
```

The crop is rice, so `False` is right. In the first version, Python reads `"sorghum"` as a separate condition, and any text that isn't empty counts as true. (`bool()` shows how Python judges a value.) Write the full comparison on **both** sides.

## Practical applications

Choosing which records to keep: "plots from 2026 with a yield above 3 and no flooding".

## Exercises

**Level 1**

1. Predict: `True and False`, `False or True`, `not (5 > 3)`.
2. Rewrite `temp > 15 and temp < 30` in the shorter form.

**Level 2**

3. With `age_days = 24` and `height_cm = 18`, print whether a seedling is ready to transplant. It must be at least 21 days old and between 15 and 25 cm tall, including both limits.

## Challenge

4. Using only `and`, `or` and `not`, write an expression that is `True` when **exactly one** of `a` and `b` is true. Test all four combinations.

## Summary

`and` needs both, `or` needs at least one, and `not` reverses. Use brackets, and write each comparison in full.

## Further reading

- [Boolean operations](https://docs.python.org/3/library/stdtypes.html#boolean-operations-and-or-not)

[← Previous](07-booleans-and-comparisons.md) | [Stage overview](../README.md) | [Next: Stage 01 assessment →](../assessment.md)

# Lesson 7: Booleans and comparisons

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/07-booleans-and-comparisons.ipynb)

## Learning objectives

- Use the six comparison operators.
- Tell `=` and `==` apart.
- Compare decimal numbers safely.

## Introduction

Is the soil too dry? Is this plant taller than 150 cm? Programs make decisions by asking questions whose answer is yes or no.

## The idea in plain English

A **Boolean** is a value that is either `True` or `False`. A comparison is a question, and a Boolean is its answer.

| Operator | Question |
|---|---|
| `==` | Are they equal? |
| `!=` | Are they different? |
| `<` and `>` | Is the left smaller? Is it larger? |
| `<=` and `>=` | Smaller or equal? Larger or equal? |

## Why it matters

Every decision in Stage 02, and every data filter in Stage 12, is built on a comparison.

## Simple examples

```python
soil_moisture = 18
print(soil_moisture < 20)
print(soil_moisture == 20)

is_dry = soil_moisture < 20
print(is_dry)
```

Output:

```text
True
False
True
```

**Line by line:** 18 is below 20, so the first comparison is `True`. 18 isn't 20, so the second is `False`. The answer can be stored like any other value. Names starting with `is_` or `has_` read well for Booleans.

**One `=` or two?** `x = 5` is an instruction: set x to 5. `x == 5` is a question: is x equal to 5?

## Comparing text

```python
print("maize" == "Maize")
print("Maize".lower() == "maize")
print("a" < "b")
```

Output:

```text
False
True
True
```

Capital letters count, so convert to small letters before comparing. With text, `<` roughly means "comes earlier in the alphabet", but all capitals come before small letters.

## Comparing decimals

```python
import math

total = 0.1 + 0.2
print(total == 0.3)
print(math.isclose(total, 0.3))
```

Output:

```text
False
True
```

Lesson 3 showed that decimals are approximate, so `==` can fail by a hair's breadth. `math.isclose` asks "are these equal, apart from a tiny rounding error?"

> **Coming from R?** R's `TRUE` is `True` here: capital first letter only. `math.isclose()` does the job of `isTRUE(all.equal())`.

## Common mistakes

- Writing `=` when you mean `==`.
- Writing `true` or `TRUE` instead of `True`.
- Comparing text with a number: `"5" == 5` is `False`, with no error to warn you.
- Writing `=>` instead of `>=`.

## Practical applications

Quality checks on data: is the germination percentage between 0 and 100? Is the plant height above zero?

## Exercises

**Level 1**

1. Predict: `5 >= 5`, `"a" == "A"`, `7 != 8`, `"10" == 10`.
2. What is the difference between `x = 3` and `x == 3`?

**Level 2**

3. Ask the user for a soil pH and print `Acidic: True` or `Acidic: False`. Acidic means below 7.

## Challenge

4. Without `if`, print `True` when a whole number typed by the user is even. Hint: think about `%`.

## Summary

Comparisons give `True` or `False`. Use `==` to ask and `=` to assign. Use `math.isclose` for decimals.

## Further reading

- [Comparisons in the Python documentation](https://docs.python.org/3/library/stdtypes.html#comparisons)
- [math.isclose](https://docs.python.org/3/library/math.html#math.isclose)

[← Previous](06-input-and-conversion.md) | [Stage overview](../README.md) | [Next: Logical operators →](08-logical-operators.md)

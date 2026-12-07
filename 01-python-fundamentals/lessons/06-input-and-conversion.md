# Lesson 6: Input and type conversion

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/06-input-and-conversion.ipynb)

## Learning objectives

- Ask the user for a value.
- Convert between strings and numbers.
- Explain why `input()` needs conversion.

## Introduction

Until now, changing a value meant editing the script. `input()` lets the person running the program type a value in.

## The idea in plain English

`input()` shows a message, waits for the user to type and press Enter, then hands you what they typed, **always as text**.

Even if the user types `12`, you get the string `"12"`. It looks like a number but behaves like text. **Type conversion** turns it into a real number.

## Why it matters

Nearly all data from outside a program, whether typed or read from a file, arrives as text.

## Syntax

| Tool | Converts to | Example | Result |
|---|---|---|---|
| `int()` | Whole number | `int("12")` | `12` |
| `float()` | Decimal number | `float("3.5")` | `3.5` |
| `str()` | Text | `str(12)` | `"12"` |

## Simple examples

First, the surprise:

```python
typed = "12"
print(typed * 2)
print(int(typed) * 2)
```

Output:

```text
1212
24
```

**Line by line:** `"12"` is text, so `* 2` repeats it. `int(typed)` makes a real number, so `* 2` doubles it.

Now with real input. In Colab, a box appears under the cell. In a VS Code notebook, it appears at the top of the window. For a VS Code script, type in the terminal panel. Here the user typed `5` and then `2.5`:

<!-- stdin: 5|2.5 -->
```python
rows = int(input("Number of rows: "))
row_length_m = float(input("Row length in metres: "))
print(f"Total row length: {rows * row_length_m} m")
```

Output (including what the user typed):

```text
Number of rows: 5
Row length in metres: 2.5
Total row length: 12.5 m
```

**Line by line:** read line 1 from the inside out. `input` gets `"5"`, `int` turns it into `5`, and the name `rows` is attached. Use `int` for things you count and `float` for things you measure.

## Common mistakes

```python error
print(int("3.5"))
```

Output:

```text
ValueError: invalid literal for int() with base 10: '3.5'
```

`int()` accepts only text that looks like a whole number. Use `float("3.5")`.

Another trap is that `int(3.9)` gives `3`. It cuts off the decimals and does not round. Use `round(3.9)` for that.

If the user types `five`, the program stops with the same `ValueError`. Stage 06 shows how to handle that politely.

> **Coming from R?** `as.integer()`, `as.numeric()` and `as.character()` match `int()`, `float()` and `str()`. R turns bad text into `NA` with a warning. Python stops with an error.

## Practical applications

A small field calculator: the user types a plot's area and grain weight, and the program prints the yield.

## Exercises

**Level 1**

1. What is the type of `input("Age: ")` if the user types 30?
2. Predict: `"4" + "5"`, then `int("4") + int("5")`.

**Level 2**

3. Ask for a temperature in Celsius and print it in Fahrenheit, with 1 decimal place. The formula is C × 9/5 + 32.
4. Fix this program:

```python exercise
price = input("Price per kg: ")
weight = input("Weight in kg: ")
print("Cost:", price * weight)
```

## Challenge

5. Ask for the number of seeds planted and the number that germinated. Print the germination percentage with 1 decimal place. What happens if someone enters 0 seeds planted?

## Summary

`input()` always gives text. Convert it with `int()` for counts or `float()` for measurements before calculating.

## Further reading

- [Built-in functions: input](https://docs.python.org/3/library/functions.html#input)

[← Previous](05-output-and-f-strings.md) | [Stage overview](../README.md) | [Next: Booleans and comparisons →](07-booleans-and-comparisons.md)

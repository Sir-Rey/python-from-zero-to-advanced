# Lesson 5: Output and f-strings

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/01-python-fundamentals/05-output-and-f-strings.ipynb)

## Learning objectives

- Put values inside text with f-strings.
- Control decimal places and alignment.
- Control how `print` separates and ends its output.

## Introduction

`4.199999999` is a poor way to report a yield. **f-strings** let you place values inside text and choose how they look.

## The idea in plain English

An f-string is a form with blanks. You write the sentence, and Python fills in whatever is inside the curly braces.

## Why it matters

Clear output with units and sensible decimals prevents misreading, and the code stays readable.

## Syntax

```text
f"text {value} more text"
f"text {value:format} more text"
```

The `f` goes just before the opening quotation mark. After a colon, you can add a format.

## Simple examples

```python
plot = 7
yield_t_ha = 4.1987

print(f"Plot {plot} yielded {yield_t_ha:.2f} t/ha")
print(f"Double that is {yield_t_ha * 2:.1f}")
```

Output:

```text
Plot 7 yielded 4.20 t/ha
Double that is 8.4
```

**Line by line:** `{plot}` is replaced by 7, with no conversion needed. `:.2f` means "show 2 decimal places". The braces can hold a calculation, not just a name.

## Useful formats

| Format | Meaning | Example | Shows |
|---|---|---|---|
| `:.1f` | 1 decimal place | `f"{3.456:.1f}"` | `3.5` |
| `:,` | Thousands separator | `f"{12500:,}"` | `12,500` |
| `:.1%` | Percentage | `f"{0.873:.1%}"` | `87.3%` |
| `:03d` | Whole number, padded with zeros to 3 digits | `f"{7:03d}"` | `007` |
| `:<10` | Left-aligned in 10 spaces | `f"{'A':<10}"` | `A` and 9 spaces |
| `:>8.2f` | Right-aligned in 8 spaces, 2 decimals | `f"{4.2:>8.2f}"` | 4 spaces and `4.20` |

Alignment makes simple tables:

```python
print(f"{'Variety':<10}{'Yield':>8}")
print(f"{'A':<10}{4.2:>8.2f}")
print(f"{'B':<10}{3.95:>8.2f}")
```

Output:

```text
Variety      Yield
A             4.20
B             3.95
```

Single quotation marks are used inside the braces because the whole string uses double ones.

## More about print

```python
print("A", "B", "C", sep=" | ")
print("Loading", end="...")
print("done")
print("Line 1\nLine 2")
```

Output:

```text
A | B | C
Loading...done
Line 1
Line 2
```

**Line by line:** `sep` sets what goes between items. `end` replaces the line break that normally follows. `\n` inside a string means "new line".

> **Coming from R?** f-strings do the job of `paste0()` and `sprintf()`, and look much like `glue::glue("Plot {plot}")`.

## Common mistakes

- **Forgetting the `f`**: `print("Plot {plot}")` shows the braces as they are.
- **Thinking formatting changes the number.** `:.2f` changes only the display. The variable keeps all its digits.
- **Windows paths**: in `"C:\new"`, Python reads `\n` as a new line. Write `"C:/new"`, or `r"C:\new"`, where `r` means "raw".

## Practical applications

Zero-padded file names such as `plot_007.jpg` sort correctly. Without padding, `plot_10` comes before `plot_2`.

## Exercises

**Level 1**

1. What does `f"{2.71828:.3f}"` show?
2. Fix this: `print("The mean is {mean:.1f}")`

**Level 2**

3. With `germinated = 46` and `planted = 50`, print `Germination: 92.0%`.
4. Print the file name `leaf_0042.png` from `image_number = 42`.

## Challenge

5. Print a neatly aligned table of three crops, with their price per kg (2 decimals) and the number of bags.

## Summary

Put `f` before the quotation mark and values in braces. Formats after the colon change the display, not the value.

## Further reading

- [The Python Tutorial: Formatted String Literals](https://docs.python.org/3/tutorial/inputoutput.html#formatted-string-literals)

[← Previous](04-strings.md) | [Stage overview](../README.md) | [Next: Input and conversion →](06-input-and-conversion.md)

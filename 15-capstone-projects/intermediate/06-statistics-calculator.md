# Project 6: Statistics calculator

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/06-statistics-calculator.ipynb)

## Problem statement

Build your own statistics tools from basic arithmetic. You'll use libraries for this later, but writing the formulas once shows you what the numbers mean.

## Learning objectives

- Turn formulas into code.
- Check your work against a trusted library.
- Refuse input that has no meaningful answer.

## Required concepts

Functions (Stage 04), raising exceptions (Stage 06), dictionaries (Stage 03).

## Requirements

1. Write `mean`, `median`, `modes`, `variance`, `sd` and `standard_error`.
2. `modes` returns a sorted list, because several values can tie.
3. Use the **sample** variance, which divides by n - 1.
4. Raise a `ValueError` for an empty list, and for a variance with fewer than 2 values.
5. `describe(values)` prints a small report.

| Statistic | How to calculate it |
|---|---|
| Variance | Add up (value - mean) squared, then divide by (n - 1) |
| Standard deviation (SD) | Square root of the variance |
| Standard error | SD divided by the square root of n |

## Step-by-step guidance

1. Work out the mean and variance of `[4, 6, 8]` on paper: 6 and 4.
2. Write each function in terms of the earlier ones. For example, `sd` calls `variance`.
3. For `modes`, count first, then find the highest count.
4. Compare with Python's `statistics` module.

## Expected output

For `describe([142, 150, 150, 158, 165])`:

```text
n       5
mean    153.0
median  150
modes   [150]
sd      8.8
se      3.9
```

A useful pattern for testing that something fails:

```python exercise
def raises_value_error(function, values):
    """Return True if the function raises a ValueError."""
    try:
        function(values)
    except ValueError:
        return True
    return False
```

## Your program

```python exercise
def mean(values):
    """Return the mean."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
import math
import statistics

data = [4.2, 3.6, 5.0, 4.4, 3.6]
assert math.isclose(mean(data), statistics.mean(data))
assert median(data) == statistics.median(data)
assert modes([1, 2, 2, 3, 3]) == [2, 3]
assert math.isclose(variance([4, 6, 8]), 4)
assert math.isclose(sd(data), statistics.stdev(data))
assert math.isclose(standard_error([4, 6, 8]), 2 / math.sqrt(3))
assert raises_value_error(mean, [])
assert raises_value_error(variance, [5])
print("All tests passed")
```

## Extension challenges

- Add a 95% confidence interval. For larger samples, use the mean plus or minus 1.96 standard errors. Find out why small samples need a different number.
- Write `correlation(x, y)` and test it with data that rises together perfectly.
- Read the values from a file.

[All projects](../README.md) | [Next project →](07-csv-analyser.md)

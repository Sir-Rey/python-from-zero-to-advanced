# Project 7: CSV data analyser

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/07-csv-analyser.ipynb)

## Problem statement

You receive many CSV files, and each time you ask the same questions. How many rows are there? Which columns? What's missing? Build a tool that answers them for **any** CSV file.

## Learning objectives

- Write code that doesn't depend on particular column names.
- Work out whether a column holds numbers or text.

## Required concepts

CSV files (Stage 05), `try` and `except` (Stage 06), functions (Stage 04).

## Requirements

1. `load_rows(path)` reads a CSV into a list of dictionaries, and raises a `ValueError` if there are no rows.
2. `column_type(values)` returns `"number"` if every non-empty value is a number, `"empty"` if all are empty, and otherwise `"text"`.
3. `summarise_column(values)` returns a dictionary with `type` and `missing`. Number columns also have `min`, `mean` and `max`, and text columns have `unique`.
4. `analyse(path)` prints one line for each column.

## Step-by-step guidance

1. Write `column_type` first. It is the key to everything else.
2. Get one column with `[row[name] for row in rows]`.
3. Leave out empty strings before you calculate.
4. Try it on the sorghum trial, then on a file of your own.

Get the practice data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

## Expected output

For `analyse("sorghum_trial.csv")`:

```text
24 rows, 7 columns
plot             number  missing 0  min 1, mean 12.50, max 24
block            number  missing 0  min 1, mean 2.50, max 4
variety          text    missing 0  3 different values
protection       text    missing 0  2 different values
height_cm        number  missing 1  min 133, mean 151.74, max 175
bird_damage_pct  number  missing 1  min 2, mean 17.30, max 44
yield_t_ha       number  missing 1  min 2.4, mean 3.58, max 4.7
```

## Your program

```python exercise
import csv


def column_type(values):
    """Return "number", "text" or "empty"."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
assert column_type(["1", "2.5", ""]) == "number"
assert column_type(["1", "tall"]) == "text"
assert column_type(["", ""]) == "empty"
assert summarise_column(["4", "", "6"]) == {
    "type": "number", "missing": 1, "min": 4, "mean": 5, "max": 6,
}
assert summarise_column(["a", "b", "a"]) == {"type": "text", "missing": 0, "unique": 2}
print("All tests passed")
```

## Extension challenges

- Save the summary as a new CSV.
- Treat `NA`, `n/a` and `-` as missing too.
- Warn when a text column contains values that differ only in capitals or spaces, such as `Net` and `net`.
- `plot` and `block` look like numbers, but their means are meaningless. How could a user tell your tool to treat them as labels?

[← Previous project](06-statistics-calculator.md) | [All projects](../README.md) | [Next project →](08-student-records.md)

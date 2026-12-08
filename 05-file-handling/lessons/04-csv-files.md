# Lesson 4: CSV files

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/04-csv-files.ipynb)

## Learning objectives

- Read a CSV file into a list of dictionaries.
- Convert values and handle missing ones.
- Write a CSV file.

## Introduction

**CSV** stands for comma-separated values. It is a table saved as plain text. Excel, R, Python and most instruments can read it, so it is the common language of data.

## The idea in plain English

Each line is a row. Commas separate the columns. The first line usually holds the column names:

```text
variety,yield_t_ha
A,4.2
B,3.6
```

## Why it matters

Most data you receive as a researcher will arrive as CSV, or can be turned into it.

## Simple examples

### Read rows as dictionaries

```python
import csv
from pathlib import Path

Path("small.csv").write_text("variety,yield_t_ha\nA,4.2\nB,3.6\n", encoding="utf-8")

with open("small.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

print(rows)
print(rows[0]["variety"])
```

Output:

```text
[{'variety': 'A', 'yield_t_ha': '4.2'}, {'variety': 'B', 'yield_t_ha': '3.6'}]
A
```

**Line by line:** `csv.DictReader` uses the first line as keys and turns each row into a dictionary. `list(...)` reads them all. `newline=""` is what the `csv` module recommends whenever you open a CSV file.

### Everything is text

```python continue
print(rows[0]["yield_t_ha"] + rows[1]["yield_t_ha"])
print(float(rows[0]["yield_t_ha"]) + float(rows[1]["yield_t_ha"]))
```

Output:

```text
4.23.6
7.800000000000001
```

`4.23.6` is two pieces of text stuck together. Convert before you calculate.

### Write a CSV

```python
import csv

results = [
    {"variety": "A", "mean": 4.4},
    {"variety": "B", "mean": 3.6},
]

with open("means.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["variety", "mean"])
    writer.writeheader()
    writer.writerows(results)

with open("means.csv", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
variety,mean
A,4.4
B,3.6
```

`fieldnames` sets the order of the columns. `writeheader` writes the first line, and `writerows` writes the rest.

## More examples: a sorghum trial

These examples use the course's [simulated sorghum trial](../../datasets/README.md), which tests whether nets reduce bird damage. Run this cell first to download the file:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

### Load it and take a look

```python
import csv


def load_rows(file_name):
    """Read a CSV file into a list of dictionaries."""
    with open(file_name, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


rows = load_rows("sorghum_trial.csv")
print(len(rows), "rows")
print(list(rows[0]))
print(list(rows[0].values()))
```

Output:

```text
24 rows
['plot', 'block', 'variety', 'protection', 'height_cm', 'bird_damage_pct', 'yield_t_ha']
['1', '1', 'A', 'none', '148', '32', '2.9']
```

Always look at the number of rows and the column names first.

### Find missing values

```python continue
for row in rows:
    for column, value in row.items():
        if value == "":
            print(f"Plot {row['plot']} has no {column}")
```

Output:

```text
Plot 10 has no height_cm
Plot 15 has no bird_damage_pct
Plot 22 has no yield_t_ha
```

### Convert, with None for missing

```python continue
def to_number(text):
    """Return a float, or None if the text is empty."""
    if text.strip() == "":
        return None
    return float(text)


print(to_number("4.2"), to_number(""))

for row in rows:
    for column in ["height_cm", "bird_damage_pct", "yield_t_ha"]:
        row[column] = to_number(row[column])
print(rows[0])
```

Output:

```text
4.2 None
{'plot': '1', 'block': '1', 'variety': 'A', 'protection': 'none', 'height_cm': 148.0, 'bird_damage_pct': 32.0, 'yield_t_ha': 2.9}
```

### Filter

```python continue
heavy_damage = [row for row in rows if row["bird_damage_pct"] is not None and row["bird_damage_pct"] > 40]
for row in heavy_damage:
    print(row["plot"], row["variety"], row["protection"], row["bird_damage_pct"])
```

Output:

```text
5 C none 41.0
17 C none 44.0
```

The `is not None` check comes first, because Python can't compare `None` with a number.

### Compare groups

```python continue
def group_mean(rows, group_column, value_column):
    """Return the mean of a column for each group, ignoring missing values."""
    groups = {}
    for row in rows:
        if row[value_column] is not None:
            groups.setdefault(row[group_column], []).append(row[value_column])
    return {name: sum(values) / len(values) for name, values in groups.items()}


for column in ["bird_damage_pct", "yield_t_ha"]:
    for name, mean in group_mean(rows, "protection", column).items():
        print(f"{column:<16} {name:<5} {mean:.2f}")
```

Output:

```text
bird_damage_pct  none  31.09
bird_damage_pct  net   4.67
yield_t_ha       none  2.97
yield_t_ha       net   4.25
```

`.setdefault(key, [])` is a shortcut for the grouping pattern: it gets the list for that key, and creates an empty one first if needed.

### The same function, a different question

```python continue
for variety, mean in group_mean(rows, "variety", "height_cm").items():
    print(f"Variety {variety}: {mean:.1f} cm")
```

Output:

```text
Variety A: 149.9 cm
Variety B: 171.3 cm
Variety C: 136.5 cm
```

### Add a column and save

```python continue
for row in rows:
    row["is_tall"] = row["height_cm"] is not None and row["height_cm"] > 160

with open("trial_checked.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(rows)

print(len(load_rows("trial_checked.csv")), "rows saved")
print(sum(row["is_tall"] for row in rows), "tall plots")
```

Output:

```text
24 rows saved
7 tall plots
```

`sum` can count Booleans, because `True` counts as 1. The result goes into a **new** file, so the raw data stays as it was.

> **Coming from R?** `csv.DictReader` is a very basic `read.csv()` that doesn't convert numbers. In Stage 11, pandas reads a CSV and converts it in one line. Here you learn what it does for you.

## Common mistakes

**Splitting lines by hand.** Text in a CSV can contain commas inside quotation marks:

```python
import csv

line = 'S1,"Accra, Ghana",6.4'
print(line.split(","))
print(next(csv.reader([line])))
```

Output:

```text
['S1', '"Accra', ' Ghana"', '6.4']
['S1', 'Accra, Ghana', '6.4']
```

The `csv` module handles this correctly. (`next` takes the first row from the reader.)

**Forgetting `newline=""` when writing on Windows.** You get a blank line after every row.

**Overwriting your raw data.** Save to a new file name.

## Practical applications

Cleaning a trial before analysis, joining instrument exports and preparing tables for a thesis.

## Exercises

**Level 1**

1. What type is `row["yield_t_ha"]` straight after reading a CSV?
2. Why should results go into a new file?

**Level 2** (use `sorghum_trial.csv`)

3. Print the plot with the highest yield.
4. Save only the plots with nets to `net_plots.csv`. How many are there?

## Challenge

5. For each **variety**, print the mean bird damage with and without nets, and the difference between them.

## Summary

Use `csv.DictReader` and `csv.DictWriter`. Convert text to numbers, decide how to treat missing values, and never overwrite raw data.

## Further reading

- [csv](https://docs.python.org/3/library/csv.html)

[← Previous](03-paths-and-folders.md) | [Stage overview](../README.md) | [Next: JSON files →](05-json-files.md)

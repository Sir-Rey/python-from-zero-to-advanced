# Lesson 1: Importing and inspecting

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/01-importing-and-inspecting.ipynb)

## Learning objectives

- Load data from different sources.
- Inspect a new dataset with a fixed routine.

## Introduction

You've received a data file. Before any analysis, get to know it. Ten minutes of looking can save days of wrong conclusions.

## The idea in plain English

A doctor doesn't start with surgery. First come the basic checks: temperature, pulse, questions. Your data deserves the same.

## Why it matters

Most mistakes in data analysis come from not knowing what's in the data.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/field_messy.csv"
urlretrieve(url, "field_messy.csv")
```

## The first look

### How big is it?

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial.shape)
print(trial.columns.tolist())
```

Output:

```text
(24, 7)
['plot', 'block', 'variety', 'protection', 'height_cm', 'bird_damage_pct', 'yield_t_ha']
```

24 rows: 3 varieties x 2 protections x 4 blocks = 24. **Compare the number of rows with what you expect from the design.**

### Look at the rows

```python continue
print(trial.head(2))
print(trial.tail(2))
print(trial.sample(2, random_state=1).shape)
```

Output:

```text
   plot  block variety protection  height_cm  bird_damage_pct  yield_t_ha
0     1      1       A       none      148.0             32.0         2.9
1     2      1       A        net      151.0              4.0         4.1
    plot  block variety protection  height_cm  bird_damage_pct  yield_t_ha
22    23      4       C       none      139.0             39.0         2.7
23    24      4       C        net      140.0              8.0         4.7
(2, 7)
```

Problems often hide at the end, such as a row of totals. `sample` shows random rows.

### Which columns are numbers?

```python continue
print(trial.select_dtypes("number").columns.tolist())
print(trial.select_dtypes(exclude="number").columns.tolist())
```

Output:

```text
['plot', 'block', 'height_cm', 'bird_damage_pct', 'yield_t_ha']
['variety', 'protection']
```

Run `trial.info()` for the full picture.

### What's missing?

```python continue
missing = trial.isna().sum()
print(missing[missing > 0])
```

Output:

```text
height_cm          1
bird_damage_pct    1
yield_t_ha         1
dtype: int64
```

### Are the numbers believable?

```python continue
print(trial[["height_cm", "bird_damage_pct", "yield_t_ha"]].describe().round(1))
```

Output:

```text
       height_cm  bird_damage_pct  yield_t_ha
count       23.0             23.0        23.0
mean       151.7             17.3         3.6
std         14.6             15.0         0.7
min        133.0              2.0         2.4
25%        138.5              4.5         3.0
50%        150.0              8.0         3.5
75%        168.5             31.0         4.2
max        175.0             44.0         4.7
```

Look at `min` and `max` first. A height of 1,500 or a damage of 130% would show up here.

### What are the categories?

```python continue
for column in ["variety", "protection", "block"]:
    print(column, trial[column].value_counts().sort_index().to_dict())
```

Output:

```text
variety {'A': 8, 'B': 8, 'C': 8}
protection {'net': 12, 'none': 12}
block {1: 6, 2: 6, 3: 6, 4: 6}
```

A spelling mistake such as `nett` would appear as an extra group.

### Is every combination there?

```python continue
print(pd.crosstab(trial["variety"], trial["protection"]))
print(trial.duplicated(subset=["block", "variety", "protection"]).sum(), "duplicates")
```

Output:

```text
protection  net  none
variety
A             4     4
B             4     4
C             4     4
0 duplicates
```

The design is **balanced**: four plots in every cell.

## Now a messy file

```python
import pandas as pd

messy = pd.read_csv("field_messy.csv")
print(messy.shape)
print(messy.columns.tolist())
print(messy.select_dtypes("number").columns.tolist())
```

Output:

```text
(10, 5)
['Plot ', 'Variety', 'Height (cm)', 'Sown', 'Notes']
['Plot ']
```

Two warning signs. The first column is `'Plot '`, with a space at the end. And `Height (cm)` isn't numeric, so something in it is text.

### Find the troublemakers

```python continue
heights = pd.to_numeric(messy["Height (cm)"], errors="coerce")
problem = heights.isna() & messy["Height (cm)"].notna()
print(messy.loc[problem, "Height (cm)"].tolist())
print(heights.min(), heights.max())
```

Output:

```text
['172 cm']
-99.0 1380.0
```

`errors="coerce"` turns anything unreadable into a missing value. Comparing before and after shows which cells caused it. We can also see -99 (a code for missing) and 1380 (a typing mistake?). The `n/a` cell was already read as missing. We'll fix all this in the next lesson.

## More ways to load data

### Options of read_csv

```python
from pathlib import Path

import pandas as pd

Path("export.csv").write_text(
    "Station 3\nplot;date;height\n1;14/06/2026;150,5\n2;15/06/2026;-99\n", encoding="utf-8"
)
data = pd.read_csv("export.csv", sep=";", skiprows=1, decimal=",", na_values=["-99"])
data["date"] = pd.to_datetime(data["date"], format="%d/%m/%Y")
print(data["height"].tolist(), data["date"].dt.day.tolist())
```

Output:

```text
[150.5, nan] [14, 15]
```

| Option | Use it when |
|---|---|
| `sep=";"` | Columns are separated by semicolons |
| `decimal=","` | Decimals are written 150,5 |
| `skiprows=1` | There are title lines above the header |
| `na_values=["-99"]` | Missing values have a code |
| `encoding="utf-8-sig"` | The file came from Excel |
| `usecols=[...]` | You need only a few columns |

### Straight from the web

```python exercise
trial = pd.read_csv(
    "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
)
```

### Many files at once

```python
from pathlib import Path

import pandas as pd

Path("weeks").mkdir(exist_ok=True)
for week in [1, 2]:
    Path(f"weeks/week_{week}.csv").write_text(f"plot,height\n1,{week * 10}\n2,{week * 12}\n", encoding="utf-8")

tables = [pd.read_csv(path).assign(source=path.stem) for path in sorted(Path("weeks").glob("*.csv"))]
everything = pd.concat(tables, ignore_index=True)
print(everything.shape, everything["source"].nunique())
```

Output:

```text
(4, 3) 2
```

`assign` adds a column with the file's name, so you always know where a row came from.

## Your own inspection function

```python
import pandas as pd


def inspect(data):
    """Return one line of facts about each column."""
    return pd.DataFrame(
        {
            "missing": data.isna().sum(),
            "unique": data.nunique(),
            "numeric": [pd.api.types.is_numeric_dtype(data[column]) for column in data],
        }
    )


print(inspect(pd.read_csv("sorghum_trial.csv")))
```

Output:

```text
                 missing  unique  numeric
plot                   0      24     True
block                  0       4     True
variety                0       3    False
protection             0       2    False
height_cm              1      22     True
bird_damage_pct        1      18     True
yield_t_ha             1      20     True
```

> **Coming from R?** `info()` and `describe()` do the jobs of `str()` and `summary()`, and `crosstab` is `table()`.

## Common mistakes

- Starting with a statistical test.
- Trusting `head()` alone.
- Opening a CSV in Excel and saving it again. Excel may change dates and codes.

## Practical applications

Checking data on the day it's collected, while you can still go back to the field.

## Exercises

**Level 1**

1. What does `describe()` reveal that `head()` doesn't?
2. What does `errors="coerce"` do?

**Level 2**

3. For `field_messy.csv`, list the different values of `Variety`, using `repr` to reveal spaces.
4. Check whether any plot number in `field_messy.csv` appears twice.

## Challenge

5. Write `check_design(data, factors, expected)`, which returns the combinations of factors that don't have the expected number of rows.

## Summary

Shape, rows, types, missing values, ranges, categories, design. Do it every time.

## Further reading

- [pandas: IO tools](https://pandas.pydata.org/docs/user_guide/io.html)

[Stage overview](../README.md) | [Next: Cleaning data →](02-cleaning-data.md)

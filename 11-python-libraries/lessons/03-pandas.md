# Lesson 3: pandas

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/03-pandas.ipynb)

## Learning objectives

- Read a CSV file into a table.
- Select rows and columns.
- Summarise by group.

## At a glance

| | |
|---|---|
| **What it is** | A library for tables of data |
| **Why it exists** | NumPy has no column names and can't easily mix text, numbers and dates |
| **Install** | `python -m pip install pandas` |
| **Import** | `import pandas as pd` |
| **Main objects** | `DataFrame` (a table) and `Series` (a column) |
| **Limits** | The data must fit in memory |
| **Use it when** | Your data looks like a spreadsheet |

## The idea in plain English

A DataFrame is a spreadsheet that you control with code. Each column has a name and a type, and each row has a label called the **index**.

## Why it matters

In Stage 05 you needed about 20 lines to load, clean and group a CSV. With pandas it takes three.

## Simple examples

### Make a table

```python
import pandas as pd

crops = pd.DataFrame({"crop": ["maize", "rice", "sorghum"], "price": [3.5, 7.0, 4.0]})
print(crops)
print(crops.shape)
```

Output:

```text
      crop  price
0    maize    3.5
1     rice    7.0
2  sorghum    4.0
(3, 2)
```

### Read a CSV

Download the practice data first:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial.head(3))
print(trial.shape)
```

Output:

```text
   plot  block variety protection  height_cm  bird_damage_pct  yield_t_ha
0     1      1       A       none      148.0             32.0         2.9
1     2      1       A        net      151.0              4.0         4.1
2     3      1       B       none      172.0             18.0         3.4
(24, 7)
```

pandas worked out the column types and turned empty cells into `NaN` by itself.

### What is missing?

```python continue
print(trial.isna().sum())
```

Output:

```text
plot               0
block              0
variety            0
protection         0
height_cm          1
bird_damage_pct    1
yield_t_ha         1
dtype: int64
```

### One column

```python continue
print(trial["yield_t_ha"].mean().round(2))
print(trial["yield_t_ha"].max())
print(trial["variety"].unique().tolist())
```

Output:

```text
3.58
4.7
['A', 'B', 'C']
```

Missing values are skipped automatically.

### Several columns

```python continue
print(trial[["plot", "variety", "yield_t_ha"]].head(2))
```

Output:

```text
   plot variety  yield_t_ha
0     1       A         2.9
1     2       A         4.1
```

The inner brackets make a list of names.

### Filter rows

```python continue
high = trial[trial["yield_t_ha"] > 4.4]
print(high[["plot", "variety", "protection", "yield_t_ha"]])
```

Output:

```text
    plot variety protection  yield_t_ha
5      6       C        net         4.5
11    12       C        net         4.6
23    24       C        net         4.7
```

This uses a mask, just like NumPy.

### Rows and columns together

```python continue
print(trial.loc[trial["bird_damage_pct"] > 40, ["plot", "variety", "bird_damage_pct"]])
```

Output:

```text
    plot variety  bird_damage_pct
4      5       C             41.0
16    17       C             44.0
```

`.loc[rows, columns]` is the clearest way to select.

## More examples

### Add a column

```python continue
trial["height_m"] = trial["height_cm"] / 100
print(trial[["height_cm", "height_m"]].head(2))
```

Output:

```text
   height_cm  height_m
0      148.0      1.48
1      151.0      1.51
```

### Sort

```python continue
print(trial.sort_values("yield_t_ha", ascending=False)[["plot", "yield_t_ha"]].head(3))
```

Output:

```text
    plot  yield_t_ha
23    24         4.7
11    12         4.6
5      6         4.5
```

### Group

```python continue
print(trial.groupby("protection")["yield_t_ha"].mean().round(2))
```

Output:

```text
protection
net     4.25
none    2.97
Name: yield_t_ha, dtype: float64
```

Read it as: group by protection, take the yield, calculate the mean. Nets add about 1.3 t/ha in this simulated data.

### Several statistics

```python continue
print(trial.groupby("variety")["height_cm"].agg(["count", "mean", "std"]).round(1))
```

Output:

```text
         count   mean  std
variety
A            8  149.9  2.2
B            7  171.3  2.6
C            8  136.5  2.4
```

### Two groups at once

```python continue
print(trial.pivot_table(index="variety", columns="protection", values="yield_t_ha").round(2))
```

Output:

```text
protection   net  none
variety
A           4.15  2.92
B           4.00  3.35
C           4.55  2.62
```

### Count

```python continue
print(trial.groupby(["variety", "protection"]).size().tolist())
```

Output:

```text
[4, 4, 4, 4, 4, 4]
```

### Save

```python continue
summary = trial.groupby("variety", as_index=False)["yield_t_ha"].mean().round(2)
summary.to_csv("summary.csv", index=False)
print(open("summary.csv", encoding="utf-8").read())
```

Output:

```text
variety,yield_t_ha
A,3.54
B,3.63
C,3.59
```

`index=False` leaves out the row numbers.

### Excel

```python exercise
trial = pd.read_excel("trial.xlsx", sheet_name="Sheet1")
trial.to_excel("clean.xlsx", index=False)
```

This needs the `openpyxl` package. Colab already has it.

### Change values safely

```python
import pandas as pd

plots = pd.DataFrame({"plot": [1, 2], "height": [150, -99]})
plots.loc[plots["height"] < 0, "height"] = None
print(plots["height"].isna().tolist())
```

Output:

```text
[False, True]
```

To change values, use a single `.loc[rows, column] = ...`. Two pairs of brackets in a row, as in `plots[mask]["height"] = 0`, don't work.

> **Coming from R?** A DataFrame is a `data.frame`. `trial[trial["x"] > 4]` is `subset()`, `groupby().mean()` is `group_by() |> summarise()`, and `NaN` is `NA`, except that pandas skips it by default.

## Common mistakes

- **Forgetting the quotation marks:** `trial[yield]` fails.
- **`and` in filters.** Use `&`, with brackets: `(a > 1) & (b < 2)`.
- **Expecting a method to change the table.** `trial.sort_values(...)` returns a new table, so store it.

## Practical applications

Nearly every dataset you'll ever analyse. Stage 12 goes much deeper.

## Exercises

**Level 1**

1. What is the difference between a DataFrame and a Series?
2. What does `trial.shape` tell you?

**Level 2** (use `sorghum_trial.csv`)

3. Print the plots of variety B that have no net.
4. Calculate the mean bird damage for each variety and protection.

## Challenge

5. Add a column `damage_class`: "low" below 10, "medium" below 30, otherwise "high". Look up `pd.cut`. How many plots are in each class?

## Summary

Read with `read_csv`, select with `.loc`, and summarise with `groupby`.

## Further reading

- [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html)
- [Comparison with R](https://pandas.pydata.org/docs/getting_started/comparison/comparison_with_r.html)

[← Previous](02-numpy.md) | [Stage overview](../README.md) | [Next: Matplotlib →](04-matplotlib.md)

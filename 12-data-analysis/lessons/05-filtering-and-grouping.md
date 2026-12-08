# Lesson 5: Filtering and grouping

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/05-filtering-and-grouping.ipynb)

## Learning objectives

- Select exactly the rows you need.
- Summarise groups in several ways.
- Recognise when an average misleads.

## Introduction

Most research questions sound like this: "What is the average X for each Y?" Grouping answers them.

## The idea in plain English

Sort your mail into piles, count each pile, and write the counts in a table. pandas calls this **split, apply, combine**.

## Why it matters

Nearly every results table in a paper is a `groupby`.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(len(trial))
```

Output:

```text
24
```

## Filtering

### Two conditions

```python continue
print(trial[(trial["variety"] == "C") & (trial["protection"] == "net")]["yield_t_ha"].tolist())
```

Output:

```text
[4.5, 4.6, 4.4, 4.7]
```

### One of several, or a range

```python continue
print(trial["variety"].isin(["A", "B"]).sum())
print(trial["height_cm"].between(140, 150).sum())
```

Output:

```text
16
6
```

### As a sentence

```python continue
print(trial.query("protection == 'none' and bird_damage_pct > 40")["plot"].tolist())
limit = 4.5
print(trial.query("yield_t_ha > @limit")["plot"].tolist())
```

Output:

```text
[5, 17]
[12, 24]
```

`@` uses a Python variable.

### The best few

```python continue
print(trial.nlargest(3, "yield_t_ha")[["plot", "variety", "yield_t_ha"]])
```

Output:

```text
    plot variety  yield_t_ha
23    24       C         4.7
11    12       C         4.6
5      6       C         4.5
```

## Grouping

### A results table

```python continue
table = trial.groupby(["variety", "protection"], as_index=False).agg(
    plots=("yield_t_ha", "count"),
    mean=("yield_t_ha", "mean"),
    sd=("yield_t_ha", "std"),
)
print(table.round(2))
```

Output:

```text
  variety protection  plots  mean    sd
0       A        net      4  4.15  0.13
1       A       none      4  2.92  0.17
2       B        net      3  4.00  0.10
3       B       none      4  3.35  0.13
4       C        net      4  4.55  0.13
5       C       none      4  2.62  0.17
```

Each line inside `agg` reads: new name = (column, statistic). `count` leaves out missing values, so it shows that one group has only 3 plots.

### Add the standard error

```python continue
table["se"] = table["sd"] / table["plots"] ** 0.5
table["text"] = [f"{mean:.2f} ± {se:.2f}" for mean, se in zip(table["mean"], table["se"])]
print(table["text"].tolist())
```

Output:

```text
['4.15 ± 0.06', '2.92 ± 0.09', '4.00 ± 0.06', '3.35 ± 0.06', '4.55 ± 0.06', '2.62 ± 0.09']
```

### Your own statistic

```python continue
def spread(values):
    return values.max() - values.min()


print(trial.groupby("variety")["height_cm"].agg(spread).to_dict())
```

Output:

```text
{'A': 7.0, 'B': 7.0, 'C': 7.0}
```

### A two-way table

```python continue
print(trial.pivot_table(index="variety", columns="protection", values="yield_t_ha", margins=True).round(2))
```

Output:

```text
protection   net  none   All
variety
A           4.15  2.92  3.54
B           4.00  3.35  3.63
C           4.55  2.62  3.59
All         4.25  2.97  3.58
```

`margins=True` adds overall means, in the row and column called `All`.

### The best plot in each group

```python continue
best = trial.loc[trial.groupby("variety")["yield_t_ha"].idxmax(), ["variety", "plot", "yield_t_ha"]]
print(best.to_string(index=False))
```

Output:

```text
variety  plot  yield_t_ha
      A     8         4.3
      B    16         4.1
      C    24         4.7
```

`idxmax` gives the row label of the highest value.

### Keep only some groups

```python continue
large = trial.groupby("variety").filter(lambda group: group["bird_damage_pct"].max() > 30)
print(sorted(large["variety"].unique().tolist()))
```

Output:

```text
['A', 'C']
```

### Percentages

```python continue
severe = trial.assign(severe=trial["bird_damage_pct"] > 25)
print((severe.groupby("protection")["severe"].mean() * 100).round().to_dict())
```

Output:

```text
{'net': 0.0, 'none': 67.0}
```

The mean of True and False is a proportion. Careful: the missing damage counts as False here. With such data, drop it first.

### Running totals

```python
import pandas as pd

rain = pd.DataFrame({"site": ["N", "N", "S", "S"], "mm": [5, 12, 0, 8]})
rain["total"] = rain.groupby("site")["mm"].cumsum()
print(rain["total"].tolist())
```

Output:

```text
[5, 17, 0, 8]
```

### By month

```python
import pandas as pd

rain = pd.Series(
    [10, 5, 20, 8], index=pd.to_datetime(["2026-06-01", "2026-06-20", "2026-07-02", "2026-07-15"])
)
monthly = rain.resample("MS").sum()
print(monthly.tolist(), monthly.index.strftime("%b").tolist())
```

Output:

```text
[15, 28] ['Jun', 'Jul']
```

`resample` groups by time. `"MS"` means "month start".

## When averages mislead

Two farms each test varieties X and Y:

```python
import pandas as pd

farms = pd.DataFrame(
    {
        "farm": ["good soil", "good soil", "poor soil", "poor soil"],
        "variety": ["X", "Y", "X", "Y"],
        "plots": [2, 8, 8, 2],
        "total": [10, 38, 16, 3.6],
    }
)
farms["mean"] = farms["total"] / farms["plots"]
print(farms.pivot(index="farm", columns="variety", values="mean"))

overall = farms.groupby("variety")[["total", "plots"]].sum()
print((overall["total"] / overall["plots"]).round(2).to_dict())
```

Output:

```text
variety      X     Y
farm
good soil  5.0  4.75
poor soil  2.0  1.80
{'X': 2.6, 'Y': 4.16}
```

X wins on **both** farms, yet Y has the better overall average! Y was mostly grown on good soil. This is **Simpson's paradox**. Look at the groups before you trust a total, and design trials so that every variety is grown in every place.

> **Coming from R?** `groupby().agg()` is `group_by() |> summarise()`, and `transform` is a grouped `mutate()`.

## Common mistakes

- Averaging averages from groups of different sizes.
- Reporting means without the number of plots.
- Forgetting that `groupby` drops rows whose group is missing. Use `dropna=False` to keep them.

## Practical applications

Tables for reports: yield by variety, germination by seed lot, rain by month.

## Exercises

**Level 1**

1. What is the difference between `count` and `size`?
2. What does `nlargest(3, "x")` do?

**Level 2**

3. Make a table of the mean, SD and count of bird damage for each block.
4. For each variety, calculate the percentage increase in yield with nets.

## Challenge

5. Build a publication-style table: one row for each variety, one column for each protection, and cells such as `2.93 ± 0.09 (4)`.

## Summary

Filter with masks or `query`, and summarise with named `agg`. Report n, the mean and the spread, and watch out for Simpson's paradox.

## Further reading

- [pandas: Group by](https://pandas.pydata.org/docs/user_guide/groupby.html)

[← Previous](04-transforming-and-combining.md) | [Stage overview](../README.md) | [Next: Descriptive statistics and correlation →](06-descriptive-statistics.md)

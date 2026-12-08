# Lesson 4: Transforming and combining

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/04-transforming-and-combining.ipynb)

## Learning objectives

- Create new columns.
- Join tables safely.
- Reshape between wide and long.

## Introduction

The number you want is rarely the number you measured. You weigh grain but report tonnes per hectare. And your weather, plots and lab results live in three different files.

## The idea in plain English

Transforming is cooking with the ingredients you have. Joining is matching two guest lists by name.

## Why it matters

A wrong join can silently duplicate or lose rows, and every later number will be wrong.

## New columns

```python
import pandas as pd

plots = pd.DataFrame({"plot": [1, 2, 3], "grain_kg": [6.3, 5.1, 7.5], "area_m2": [15, 15, 15]})
plots["yield_t_ha"] = plots["grain_kg"] / 1000 / (plots["area_m2"] / 10_000)
print(plots["yield_t_ha"].round(2).tolist())
```

Output:

```text
[4.2, 3.4, 5.0]
```

### Several at once

```python continue
plots = plots.assign(
    above_mean=lambda data: data["yield_t_ha"] > data["yield_t_ha"].mean(),
    rank=lambda data: data["yield_t_ha"].rank(ascending=False).astype(int),
)
print(plots[["plot", "above_mean", "rank"]])
```

Output:

```text
   plot  above_mean  rank
0     1       False     2
1     2       False     3
2     3        True     1
```

`assign` returns a new table. The `lambda` receives the table as it is at that moment.

### Classes

```python
import pandas as pd

damage = pd.Series([2, 10, 28, 44])
print(pd.cut(damage, bins=[0, 10, 30, 100], labels=["low", "medium", "high"], right=False).tolist())
print(pd.qcut(damage, 2, labels=["lower half", "upper half"]).tolist())
```

Output:

```text
['low', 'medium', 'medium', 'high']
['lower half', 'lower half', 'upper half', 'upper half']
```

`cut` uses the limits you give. `qcut` makes groups of equal size.

### Choose by condition

```python
import numpy as np
import pandas as pd

ph = pd.Series([5.0, 6.5, 8.0])
print(np.select([ph < 5.5, ph > 7.5], ["add lime", "add sulphur"], default="fine").tolist())
```

Output:

```text
['add lime', 'fine', 'add sulphur']
```

### Standardise

```python
import pandas as pd

data = pd.DataFrame({"variety": ["A", "A", "B", "B"], "height": [140, 160, 170, 180]})
group = data.groupby("variety")["height"]
data["difference"] = data["height"] - group.transform("mean")
print(data["difference"].tolist())
```

Output:

```text
[-10.0, 10.0, -5.0, 5.0]
```

How tall is each plant **compared with its own variety**?

## Joining tables

```python
import pandas as pd

plots = pd.DataFrame({"plot": [1, 2, 3], "variety": ["A", "B", "Z"]})
prices = pd.DataFrame({"variety": ["A", "B", "C"], "price": [4.0, 3.5, 4.2]})

print(plots.merge(prices, on="variety"))
print(plots.merge(prices, on="variety", how="left"))
```

Output:

```text
   plot variety  price
0     1       A    4.0
1     2       B    3.5
   plot variety  price
0     1       A    4.0
1     2       B    3.5
2     3       Z    NaN
```

The default (**inner**) keeps only rows that match, so plot 3 vanished. A **left** join keeps every row of the first table, with gaps where there was no match. It's usually what you want.

### Find what didn't match

```python continue
joined = plots.merge(prices, on="variety", how="left", indicator=True)
print(joined.loc[joined["_merge"] == "left_only", "plot"].tolist())
```

Output:

```text
[3]
```

### The duplicate trap

```python
import pandas as pd

plots = pd.DataFrame({"plot": [1, 2], "variety": ["A", "A"], "kg": [5, 6]})
prices = pd.DataFrame({"variety": ["A", "A"], "price": [4.0, 4.1]})
joined = plots.merge(prices, on="variety")
print(len(plots), "->", len(joined), "rows, total", joined["kg"].sum(), "kg")
```

Output:

```text
2 -> 4 rows, total 22 kg
```

Variety A was in the price list twice, so every plot was doubled, and so was the harvest. Let pandas guard against it:

```python continue
try:
    plots.merge(prices, on="variety", validate="many_to_one")
except pd.errors.MergeError:
    print("Refused: a variety appears twice in the price list")
```

Output:

```text
Refused: a variety appears twice in the price list
```

Without `try`, the program would stop with a `MergeError`. **Always use `validate`, and compare the number of rows before and after.**

### Stack tables

```python
import pandas as pd

june = pd.DataFrame({"plot": [1, 2], "height": [20, 22]})
july = pd.DataFrame({"plot": [1, 2], "height": [80, 85]})
both = pd.concat({"June": june, "July": july}, names=["month"]).reset_index("month")
print(both["month"].tolist(), both["height"].tolist())
```

Output:

```text
['June', 'June', 'July', 'July'] [20, 22, 80, 85]
```

### Join on the nearest time

```python
import pandas as pd

photos = pd.DataFrame({"time": pd.to_datetime(["2026-06-14 08:10", "2026-06-14 12:50"]), "photo": ["a", "b"]})
weather = pd.DataFrame({"time": pd.to_datetime(["2026-06-14 08:00", "2026-06-14 13:00"]), "temp": [24, 33]})
print(pd.merge_asof(photos, weather, on="time", direction="nearest")["temp"].tolist())
```

Output:

```text
[24, 33]
```

Both tables must be sorted by time.

## Wide and long

```python
import pandas as pd

wide = pd.DataFrame({"plot": [1, 2], "week_1": [10, 12], "week_2": [20, 25]})
long = wide.melt(id_vars="plot", var_name="week", value_name="height")
long["week"] = long["week"].str.removeprefix("week_").astype(int)
print(long)
```

Output:

```text
   plot  week  height
0     1     1      10
1     2     1      12
2     1     2      20
3     2     2      25
```

Wide tables suit people. **Long (tidy) tables suit pandas, Seaborn and Statsmodels.**

### And back

```python continue
print(long.pivot(index="plot", columns="week", values="height"))
```

Output:

```text
week   1   2
plot
1     10  20
2     12  25
```

### Growth between weeks

```python continue
long = long.sort_values(["plot", "week"])
long["growth"] = long.groupby("plot")["height"].diff()
print(long["growth"].tolist())
```

Output:

```text
[nan, 10.0, nan, 13.0]
```

`diff` within a group never mixes two plots. The first week of each plot has nothing to compare with.

### Dates to days after sowing

```python
import pandas as pd

visits = pd.DataFrame({"date": pd.to_datetime(["2026-06-20", "2026-07-04"])})
visits["days_after_sowing"] = (visits["date"] - pd.Timestamp("2026-06-14")).dt.days
print(visits["days_after_sowing"].tolist())
```

Output:

```text
[6, 20]
```

> **Coming from R?** `merge(how="left")` is `left_join()`, `melt` is `pivot_longer()` and `pivot` is `pivot_wider()`.

## Common mistakes

- Joining on text with different spaces or capitals. Clean the keys first.
- Not checking the row count after a join.
- Using `apply` with a slow function when a column calculation would do.

## Practical applications

Combining field scores, lab results and weather into one table.

## Exercises

**Level 1**

1. Which join keeps all rows of the first table?
2. What does `validate="many_to_one"` check?

**Level 2**

3. Make a table with the sowing date of each block, and join it to the sorghum trial. Check that there are still 24 rows.
4. Reshape the trial so that each row is a variety and block, with one yield column for `net` and one for `none`. Add the difference.

## Challenge

5. Write `safe_merge(left, right, on)`. It does a left join, raises an error if rows are duplicated, and reports how many keys had no match.

## Summary

Calculate new columns, join with `how="left"` and `validate`, and keep your data in long form.

## Further reading

- [pandas: Merge, join, concatenate and compare](https://pandas.pydata.org/docs/user_guide/merging.html)

[← Previous](03-missing-values.md) | [Stage overview](../README.md) | [Next: Filtering and grouping →](05-filtering-and-grouping.md)

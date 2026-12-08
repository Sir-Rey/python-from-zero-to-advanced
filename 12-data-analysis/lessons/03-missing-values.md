# Lesson 3: Missing values

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/03-missing-values.ipynb)

## Learning objectives

- Find out how much is missing, and why.
- Choose between dropping, filling and keeping.
- Explain how that choice can bias a result.

## Introduction

Plot 15 has no damage score. Was the sheet lost, or was the panicle eaten completely? Those are very different, and only one of them is harmless.

## The idea in plain English

A missing value is a question, not a zero. Before you fill it or drop it, ask **why** it is missing.

| Why is it missing? | Example | Danger |
|---|---|---|
| By chance | A label blew away | Low |
| Because of something you measured | The wettest block couldn't be harvested | Medium |
| Because of the value itself | Plants too damaged to measure | **High** |

## Why it matters

If the worst plants are the ones that are missing, your average will look too good.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

## Find them

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial.isna().sum().sum(), "missing values")
print(trial[trial.isna().any(axis=1)][["plot", "variety", "protection"]])
```

Output:

```text
3 missing values
    plot variety protection
9     10       B        net
14    15       B       none
21    22       B        net
```

`any(axis=1)` asks, for each row, "is anything missing?"

### Is there a pattern?

```python continue
print(trial["yield_t_ha"].isna().groupby(trial["protection"]).sum().to_dict())
```

Output:

```text
{'net': 1, 'none': 0}
```

With only one missing yield there's no clear pattern. If nearly all of them were in one group, that would be a warning.

## How pandas treats them

```python
import pandas as pd

values = pd.Series([10, None, 20])
print(values.mean(), values.count(), len(values))
print(values.sum(), values.sum(skipna=False))
print((values > 5).tolist())
```

Output:

```text
15.0 2 3
30.0 nan
[True, False, True]
```

They're skipped in calculations, and every comparison with a missing value is `False`.

## Option 1: drop

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(len(trial.dropna()))
print(len(trial.dropna(subset=["yield_t_ha"])))
```

Output:

```text
21
23
```

The first drops a row if **anything** is missing, and loses 3 plots. The second drops only rows without a yield. If you're analysing yield, why lose a plot that lacks a height? Use `subset`.

## Option 2: fill

### With a constant

```python
import pandas as pd

birds = pd.Series([5, None, 2])
print(birds.fillna(0).tolist())
```

Output:

```text
[5.0, 0.0, 2.0]
```

This is only right if missing really means "none seen".

### With a group's mean

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
overall = trial["height_cm"].fillna(trial["height_cm"].mean())
group_means = trial.groupby("variety")["height_cm"].transform("mean")
by_variety = trial["height_cm"].fillna(group_means)
print(round(overall[9], 1), round(by_variety[9], 1))
```

Output:

```text
151.7 171.3
```

Row 9 is a plot of the tall variety B. The overall mean would make it 20 cm too short. `transform` returns one value for **every row**, so it lines up with the data.

### Along time

```python
import pandas as pd

temperature = pd.Series([20.0, None, None, 26.0, None])
print(temperature.ffill().tolist())
print(temperature.interpolate(limit_area="inside").tolist())
```

Output:

```text
[20.0, 20.0, 20.0, 26.0, 26.0]
[20.0, 22.0, 24.0, 26.0, nan]
```

`ffill` repeats the last value. `interpolate` draws a straight line between neighbours. `limit_area="inside"` stops it from guessing beyond the last real value.

### Not across a long gap

```python
import pandas as pd

temperature = pd.Series([20.0, None, None, None, 28.0, None, 30.0])
print(temperature.interpolate(limit=1).tolist())
```

Output:

```text
[20.0, 22.0, nan, nan, 28.0, 29.0, 30.0]
```

`limit=1` fills at most one value in each gap. Be careful: the first gap is now partly filled.

## The hidden cost of filling

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(3)
complete = pd.Series(rng.normal(150, 10, 100))
gappy = complete.copy()
gappy[rng.choice(100, 40, replace=False)] = None
filled = gappy.fillna(gappy.mean())
print(gappy.std() > filled.std(), round(filled.std() / gappy.std(), 2))
```

Output:

```text
True 0.77
```

The mean is fine, but the spread shrank by over 20%, because 40 values now sit exactly on the mean. Tests would then give p-values that are too small. **Don't fill values that you're about to test.**

## Biased gaps

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(4)
damage = pd.Series(rng.uniform(0, 100, 1000))
measured = damage.where(damage < 70)
print(round(damage.mean()), round(measured.mean()))
```

Output:

```text
52 36
```

Suppose plants with over 70% damage were "impossible to score". The true mean is near 50, but we'd report about 35. No method can repair this without extra information. It must be prevented in the field, for example by recording "over 70".

## Flag what you filled

```python
import pandas as pd

data = pd.DataFrame({"height": [150, None, 160]})
data["height_filled"] = data["height"].isna()
data["height"] = data["height"].fillna(data["height"].mean())
print(data)
```

Output:

```text
   height  height_filled
0   150.0          False
1   155.0           True
2   160.0          False
```

## Does it change the conclusion?

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
for name, guess in [("ignored", None), ("lowest", 3.9), ("highest", 4.7)]:
    data = trial.copy()
    if guess is not None:
        data["yield_t_ha"] = data["yield_t_ha"].fillna(guess)
    means = data.groupby("protection")["yield_t_ha"].mean()
    print(f"{name:<8} difference {means['net'] - means['none']:.2f}")
```

Output:

```text
ignored  difference 1.29
lowest   difference 1.26
highest  difference 1.33
```

We tried the lowest and highest yields seen under nets. The difference hardly moves, so the conclusion is safe. This is a **sensitivity analysis**.

## Which option?

| Situation | Choose |
|---|---|
| A few gaps by chance, and you're testing that variable | Drop those rows |
| A short gap in a time series | Interpolate |
| Missing truly means zero | Fill with 0 |
| Many gaps, or a pattern | Stop and ask a statistician |

> **Coming from R?** pandas skips missing values by default, as if `na.rm = TRUE`. `dropna(subset=...)` is `drop_na()`.

## Common mistakes

- Treating missing as zero.
- `dropna()` on a wide table, losing most of the rows.
- `value == None`, which never matches. Use `.isna()`.

## Practical applications

Sensor failures, lost labels and animals that ate the experiment.

## Exercises

**Level 1**

1. Why isn't a missing yield the same as a yield of 0?
2. What does `dropna(subset=["x"])` do?

**Level 2**

3. Fill the missing bird damage in the trial with the mean of the same variety **and** protection.
4. In `[5, None, None, None, 9]`, fill by interpolation. Would you trust it for daily rainfall? Why?

## Challenge

5. Write `missing_report(data, by)`, which gives the percentage of missing values in each column for each group.

## Summary

Ask why before you act. Drop with `subset`, fill only with good reason, flag it, and check whether the conclusion depends on it.

## Further reading

- [pandas: Working with missing data](https://pandas.pydata.org/docs/user_guide/missing_data.html)

[← Previous](02-cleaning-data.md) | [Stage overview](../README.md) | [Next: Transforming and combining →](04-transforming-and-combining.md)

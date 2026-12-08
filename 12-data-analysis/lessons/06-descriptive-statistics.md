# Lesson 6: Descriptive statistics and correlation

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/06-descriptive-statistics.ipynb)

## Learning objectives

- Choose suitable measures of centre and spread.
- Tell SD, SE and confidence intervals apart.
- Interpret a correlation carefully.

## Introduction

Before testing anything, describe it. What is typical, how much does it vary, and what goes together with what?

## The idea in plain English

If someone asks about the weather in your town, you'd give the usual temperature (**centre**) and how much it varies (**spread**). One without the other misleads: an average of 20 degrees could mean always 20, or 0 at night and 40 at noon.

## Why it matters

Choosing the wrong summary can hide the story, or invent one.

## Centre

```python
import pandas as pd

incomes = pd.Series([2, 3, 3, 4, 88])
print(incomes.mean(), incomes.median(), incomes.mode().tolist())
```

Output:

```text
20.0 3.0 [3]
```

One extreme value pulls the mean to 20, although nearly everyone has 2 to 4. The **median** is the middle value, and it stays at 3. For skewed data, report the median.

## Spread

```python
import pandas as pd

steady = pd.Series([19, 20, 21])
wild = pd.Series([0, 20, 40])
print(steady.mean(), wild.mean())
print(steady.std(), wild.std())
```

Output:

```text
20.0 20.0
1.0 20.0
```

The **standard deviation** (SD) is roughly the typical distance from the mean.

### The middle half

```python
import pandas as pd

heights = pd.Series([130, 142, 145, 150, 152, 158, 210])
q1, q3 = heights.quantile([0.25, 0.75])
print(q1, q3, q3 - q1)
```

Output:

```text
143.5 155.0 11.5
```

The **interquartile range** (IQR) covers the middle 50%. It goes with the median.

### Possible outliers

```python continue
low, high = q1 - 1.5 * (q3 - q1), q3 + 1.5 * (q3 - q1)
print(heights[(heights < low) | (heights > high)].tolist())
```

Output:

```text
[210]
```

This is the rule box plots use. It flags values to **check**, not to delete.

### Coefficient of variation

```python
import pandas as pd

data = pd.DataFrame({"height_cm": [140, 150, 160], "grain_g": [20, 30, 40]})
print((data.std() / data.mean() * 100).round(1).to_dict())
```

Output:

```text
{'height_cm': 6.7, 'grain_g': 33.3}
```

The CV is the SD as a percentage of the mean, so you can compare things with different units. Agronomists use it to judge the quality of a trial.

## SD, SE and CI

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(1)
for n in [10, 100, 1000]:
    sample = pd.Series(rng.normal(150, 10, n))
    print(f"n={n:<5} SD={sample.std():5.1f}  SE={sample.sem():5.2f}")
```

Output:

```text
n=10    SD=  6.6  SE= 2.10
n=100   SD=  8.8  SE= 0.88
n=1000  SD= 10.0  SE= 0.32
```

- **SD** describes how much the **plants** vary. It doesn't shrink with more plants.
- **SE** describes how uncertain the **mean** is. It shrinks as n grows.

```python continue
sample = pd.Series([148, 151, 152, 149, 146])
interval = stats.t.interval(0.95, len(sample) - 1, loc=sample.mean(), scale=sample.sem())
print(round(sample.mean(), 1), [round(float(end), 1) for end in interval])
```

Output:

```text
149.2 [146.2, 152.2]
```

A 95% **confidence interval** gives a plausible range for the true mean. In a paper, always say which one you show.

## Look at the shape

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(2)
normal = pd.Series(rng.normal(50, 10, 2000))
skewed = pd.Series(rng.exponential(10, 2000))
print(abs(normal.skew()) < 0.2, skewed.skew() > 1)
print(round(np.log(skewed + 1).skew(), 1) < round(skewed.skew(), 1))
```

Output:

```text
True True
True
```

**Skew** near 0 means symmetrical. Counts, such as insects per plant, are often skewed to the right. Taking logarithms can make them more symmetrical.

## Correlation

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(trial["bird_damage_pct"].corr(trial["yield_t_ha"]).round(2))
```

Output:

```text
-0.94
```

**Pearson's r** runs from -1 to 1. Here it is strongly negative: more damage goes with less yield.

### Curved but consistent

```python
import pandas as pd

x = pd.Series([1, 2, 3, 4, 5, 6])
y = x**4
print(round(x.corr(y), 2), round(x.corr(y, method="spearman"), 2))
```

Output:

```text
0.9 1.0
```

**Spearman** uses ranks. It asks "does y always rise with x?", even along a curve.

### No correlation doesn't mean no relationship

```python
import pandas as pd

temperature = pd.Series([10, 15, 20, 25, 30, 35, 40])
growth = -((temperature - 25) ** 2) + 225
print(abs(round(temperature.corr(growth), 2)), growth.tolist())
```

Output:

```text
0.0 [0, 125, 200, 225, 200, 125, 0]
```

Growth peaks at 25 degrees. The relationship is perfect, and r is 0. **Always plot the data.**

### One point can fool you

```python
import pandas as pd

x = pd.Series([1, 2, 3, 2, 1, 30])
y = pd.Series([3, 1, 2, 3, 2, 40])
print(round(x.corr(y), 2), round(x[:-1].corr(y[:-1]), 2))
```

Output:

```text
1.0 -0.29
```

### Inside the groups

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
print(round(trial["height_cm"].corr(trial["yield_t_ha"]), 2))
for protection, group in trial.groupby("protection"):
    print(protection, round(group["height_cm"].corr(group["yield_t_ha"]), 2))
```

Output:

```text
0.04
net -0.78
none 0.89
```

Overall, height and yield seem unrelated. Without nets, taller plots yield **more**. With nets, they yield **less**. The overall number hides two opposite stories.

## Correlation isn't cause

Ice cream sales and drowning rise together, because both rise in hot weather. When A and B go together, it could be that A causes B, B causes A, something else causes both, or it's chance. A **randomised experiment** is the best way to find out.

> **Coming from R?** `std()` in pandas matches `sd()` (it divides by n - 1). NumPy's `std()` doesn't, unless you add `ddof=1`.

## Common mistakes

- Reporting the mean of strongly skewed data.
- Showing SE bars because they look smaller.
- Calculating 50 correlations and reporting the best.

## Practical applications

Table 1 of nearly every paper.

## Exercises

**Level 1**

1. Which changes more when you add one extreme value: the mean or the median?
2. Which describes the variation between plants: SD or SE?

**Level 2**

3. For the trial's yield without nets, print n, the mean, the SD, the SE and the 95% confidence interval.
4. Calculate the CV of yield within each variety and protection. Which group varies most?

## Challenge

5. Create two variables that have a correlation of almost 0 but are clearly related. Plot them.

## Summary

Report centre and spread together, and say which measure you use. Plot before you trust a correlation, and look inside the groups.

## Further reading

- [SciPy: Statistics](https://docs.scipy.org/doc/scipy/tutorial/stats.html)
- [Points of significance: Error bars](https://www.nature.com/articles/nmeth.2659)

[← Previous](05-filtering-and-grouping.md) | [Stage overview](../README.md) | [Next: Exploratory data analysis →](07-exploratory-data-analysis.md)

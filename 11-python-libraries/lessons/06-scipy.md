# Lesson 6: SciPy

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/06-scipy.ipynb)

## Learning objectives

- Run common statistical tests.
- Fit a curve to data.
- Know what else SciPy offers.

## At a glance

| | |
|---|---|
| **What it is** | A toolbox for scientific computing |
| **Why it exists** | NumPy has arrays, but not statistics, curve fitting or signal processing |
| **Install** | `python -m pip install scipy` |
| **Import** | One part at a time, such as `from scipy import stats` |
| **Limits** | For regression tables and ANOVA with several factors, use Statsmodels |
| **Use it when** | You need a test, a fit, an integral or a filter |

## The idea in plain English

SciPy is the instrument room next to the lab. Each drawer (`stats`, `optimize`, `ndimage`, `signal`) holds trusted tools for one kind of job.

## Why it matters

These methods are tested by thousands of scientists. Your own version of a t-test would not be.

## Simple examples

### Compare two groups

```python
from scipy import stats

no_net = [2.9, 3.1, 2.7, 3.0]
net = [4.1, 4.3, 4.2, 4.0]
result = stats.ttest_ind(no_net, net, equal_var=False)
print(round(result.statistic, 2))
print(f"p = {result.pvalue:.5f}")
```

Output:

```text
-11.44
p = 0.00004
```

A **t-test** asks: if there were really no difference, how surprising would data like this be? That probability is the **p-value**. A small one means the data would be very surprising. `equal_var=False` gives Welch's test, a safe choice when the groups may have different spreads.

### A confidence interval

```python continue
interval = result.confidence_interval()
print(round(interval.low, 2), round(interval.high, 2))
```

Output:

```text
-1.49 -0.96
```

The difference (no net minus net) is probably within this range. It tells you **how big** the effect is, which a p-value doesn't.

### Describe

```python
from scipy import stats

summary = stats.describe([4.1, 4.3, 4.2, 4.0])
print(summary.nobs, round(summary.mean, 3), round(summary.variance, 4))
print(round(stats.sem([4.1, 4.3, 4.2, 4.0]), 4))
```

Output:

```text
4 4.15 0.0167
0.0645
```

`sem` is the standard error of the mean.

## More examples

### Paired data

```python
from scipy import stats

before = [12, 15, 11, 14, 13]
after = [14, 18, 12, 17, 14]
print(f"paired:   p = {stats.ttest_rel(before, after).pvalue:.4f}")
print(f"unpaired: p = {stats.ttest_ind(before, after).pvalue:.4f}")
```

Output:

```text
paired:   p = 0.0111
unpaired: p = 0.1636
```

When the same plants are measured twice, use the paired test. It removes the differences between plants, so it's far more sensitive.

### More than two groups

```python
from scipy import stats

a = [148, 151, 152, 149]
b = [172, 169, 175, 170]
c = [135, 138, 133, 136]
result = stats.f_oneway(a, b, c)
print(round(result.statistic, 1), result.pvalue < 0.001)
```

Output:

```text
268.4 True
```

One-way **ANOVA** asks whether at least one group mean differs. To find out which, follow up with Tukey's test:

```python continue
tukey = stats.tukey_hsd(a, b, c)
print((tukey.pvalue < 0.05).tolist())
```

Output:

```text
[[False, True, True], [True, False, True], [True, True, False]]
```

Row 0, column 1 compares A with B, and so on. Here, all pairs differ.

### When data isn't normal

```python
from scipy import stats

control = [1, 2, 2, 3, 40]
treated = [5, 6, 8, 9, 60]
print(f"{stats.mannwhitneyu(control, treated).pvalue:.3f}")
```

Output:

```text
0.094
```

The **Mann-Whitney U test** uses ranks, so one extreme value can't dominate.

### Counts

```python
from scipy import stats

germinated = [46, 4]
second_lot = [35, 15]
result = stats.chi2_contingency([germinated, second_lot])
print(f"p = {result.pvalue:.4f}")
```

Output:

```text
p = 0.0108
```

The **chi-squared test** compares counts, such as seeds that did and didn't germinate in two seed lots.

### Correlation

```python
from scipy import stats

damage = [4, 18, 28, 32, 41]
grain = [4.1, 3.4, 3.1, 2.9, 2.6]
result = stats.pearsonr(damage, grain)
print(round(result.statistic, 3))
```

Output:

```text
-0.995
```

### Fit a growth curve

```python
import numpy as np
from scipy.optimize import curve_fit


def logistic(day, maximum, rate, middle):
    """Height that rises slowly, then fast, then levels off."""
    return maximum / (1 + np.exp(-rate * (day - middle)))


days = np.array([0, 15, 30, 45, 60, 75, 90])
heights = np.array([3, 12, 41, 98, 146, 163, 168])
parameters, _ = curve_fit(logistic, days, heights, p0=[170, 0.1, 40])
maximum, rate, middle = parameters
print(f"final height {maximum:.0f} cm, fastest growth on day {middle:.0f}")
print(f"expected on day 50: {logistic(50, *parameters):.0f} cm")
```

Output:

```text
final height 170 cm, fastest growth on day 42
expected on day 50: 117 cm
```

You supply the shape of the curve, and `curve_fit` finds the numbers that match best. `p0` is your first guess.

### Area under a curve

```python
from scipy.integrate import trapezoid

days = [0, 7, 14, 21]
severity = [0, 10, 30, 60]
print(trapezoid(severity, days))
```

Output:

```text
490.0
```

In plant pathology, this is the AUDPC: the area under the disease progress curve.

### Label objects in an image

```python
import numpy as np
from scipy import ndimage

mask = np.array([[1, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 1]])
labels, count = ndimage.label(mask)
print(count, ndimage.sum(mask, labels, range(1, count + 1)).astype(int).tolist())
```

Output:

```text
2 [2, 3]
```

Two objects, with 2 and 3 pixels. You wrote this yourself in Stage 09.

## Before you trust a p-value

- It doesn't measure how big or important an effect is. Report the difference and its confidence interval.
- "p above 0.05" doesn't prove that there's no difference.
- If you run 20 tests, one will probably be "significant" by chance.
- Your design matters more than your test. Four leaves from one plant aren't four replicates.

> **Coming from R?** `ttest_ind(equal_var=False)` is R's default `t.test()`, `f_oneway` is `aov()` for one factor, and `curve_fit` is `nls()`.

## Common mistakes

- Using an unpaired test on paired data.
- Missing values in the data, which give a result of `nan`. Remove them first.
- Choosing the test after seeing which one gives the smallest p-value.

## Practical applications

Comparing treatments, modelling growth and measuring disease over a season.

## Exercises

**Level 1**

1. Which test suits the same 10 plants measured before and after spraying?
2. What does a confidence interval tell you that a p-value doesn't?

**Level 2** (use `sorghum_trial.csv`)

3. Compare bird damage with and without nets, using Welch's t-test.
4. Calculate the correlation between bird damage and yield, leaving out missing rows.

## Challenge

5. Fit a straight line with `curve_fit` to the damage and grain values above. Check your answer with `stats.linregress`.

## Summary

SciPy has trusted tests and fitting tools. Report the effect size and its uncertainty, not just p.

## Further reading

- [SciPy: Statistics](https://docs.scipy.org/doc/scipy/tutorial/stats.html)

[← Previous](05-seaborn.md) | [Stage overview](../README.md) | [Next: Statsmodels →](07-statsmodels.md)

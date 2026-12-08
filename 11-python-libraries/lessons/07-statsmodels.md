# Lesson 7: Statsmodels

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/07-statsmodels.ipynb)

## Learning objectives

- Fit a regression with a formula.
- Read a model's results.
- Run an ANOVA with several factors.

## At a glance

| | |
|---|---|
| **What it is** | Statistical models with full reports |
| **Why it exists** | SciPy covers simple tests, but not models with several variables |
| **Install** | `python -m pip install statsmodels` |
| **Import** | `import statsmodels.formula.api as smf` |
| **Main idea** | Describe a model with a formula, then fit it |
| **Limits** | For pure prediction, scikit-learn is simpler |
| **Use it when** | You want to **explain** data and report p-values |

## The idea in plain English

You write what you believe in a short sentence, such as `yield ~ damage`, which reads "yield depends on damage". Statsmodels finds the numbers, and tells you how sure you can be.

## Why it matters

This is the kind of analysis that agricultural journals expect.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd
import statsmodels.formula.api as smf

trial = pd.read_csv("sorghum_trial.csv")
print(len(trial))
```

Output:

```text
24
```

## Simple regression

```python continue
model = smf.ols("yield_t_ha ~ bird_damage_pct", data=trial).fit()
print(model.params.round(3).tolist())
print(round(model.rsquared, 2))
print(int(model.nobs), "plots used")
```

Output:

```text
[4.424, -0.046]
0.88
22 plots used
```

**Reading it:** the line is yield = 4.424 - 0.046 x damage. So each extra percent of bird damage goes with about 0.046 t/ha (46 kg) less grain. An R² of 0.88 means that damage accounts for 88% of the variation in yield. Two plots with missing values were left out.

`ols` stands for **ordinary least squares**, the usual way to fit a line.

### How sure are we?

```python continue
low, high = model.conf_int().loc["bird_damage_pct"]
print(round(low, 3), round(high, 3))
print(model.pvalues["bird_damage_pct"] < 0.001)
```

Output:

```text
-0.054 -0.038
True
```

### The full report

```python continue
report = model.summary().as_text()
print("R-squared" in report)
```

Output:

```text
True
```

Run `print(model.summary())` yourself to see the whole table. Look first at `coef`, `P>|t|`, `R-squared` and `No. Observations`.

### Predict

```python continue
new_plots = pd.DataFrame({"bird_damage_pct": [0, 20, 40]})
print(model.predict(new_plots).round(2).tolist())
```

Output:

```text
[4.42, 3.5, 2.58]
```

Don't predict far outside your data. At 100% damage this line gives nonsense.

## Two explanations at once

```python continue
model_2 = smf.ols("yield_t_ha ~ bird_damage_pct + C(variety)", data=trial).fit()
print(model_2.params.round(2).to_dict())
print(round(model_2.rsquared, 2))
```

Output:

```text
{'Intercept': 4.46, 'C(variety)[T.B]': -0.22, 'C(variety)[T.C]': 0.34, 'bird_damage_pct': -0.05}
0.97
```

`C(...)` marks a **category**. Variety A is the baseline. At the same level of damage, B yields 0.22 t/ha less than A, and C yields 0.34 more.

## ANOVA for a field trial

Our trial has blocks, varieties and protection. `*` means "both factors **and** their interaction":

```python continue
from statsmodels.stats.anova import anova_lm

full = smf.ols("yield_t_ha ~ C(block) + C(variety) * C(protection)", data=trial).fit()
table = anova_lm(full, typ=2)
for term in ["C(block)", "C(variety)", "C(protection)", "C(variety):C(protection)"]:
    print(f"{term:<26} F = {table.loc[term, 'F']:>6.2f}   p = {table.loc[term, 'PR(>F)']:.2g}")
```

Output:

```text
C(block)                   F =   1.35   p = 0.3
C(variety)                 F =   4.12   p = 0.039
C(protection)              F = 507.72   p = 2.1e-12
C(variety):C(protection)   F =  38.01   p = 2.2e-06
```

**Reading it**

- Protection has a huge effect.
- The **interaction** is significant: the benefit of a net depends on the variety. So don't talk about "the effect of nets" in general. Describe it for each variety.
- The blocks hardly differ.

`typ=2` is a sensible choice when a few plots are missing.

## Check the assumptions

The model assumes that the **residuals** (the differences between the data and the model) are roughly normal, with a similar spread everywhere.

```python continue
from scipy import stats

print(f"{stats.shapiro(full.resid).pvalue:.2f}")
```

Output:

```text
0.19
```

The Shapiro test finds no strong sign of a problem. A plot tells you more:

```python continue
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.scatter(full.fittedvalues, full.resid)
ax.axhline(0, color="black")
ax.set_xlabel("Fitted yield (t/ha)")
ax.set_ylabel("Residual (t/ha)")
plt.show()
```

You want a shapeless cloud around zero. A curve or a funnel is a warning.

## Which groups differ?

```python continue
from statsmodels.stats.multicomp import pairwise_tukeyhsd

heights = trial.dropna(subset=["height_cm"])
tukey = pairwise_tukeyhsd(heights["height_cm"], heights["variety"])
print(tukey.reject.tolist())
```

Output:

```text
[True, True, True]
```

All three pairs of varieties (A-B, A-C and B-C) differ in height.

## Yes-or-no outcomes

```python
import pandas as pd
import statsmodels.formula.api as smf

seeds = pd.DataFrame(
    {"depth_cm": [1, 1, 2, 2, 3, 3, 4, 4, 5, 5, 6, 6], "emerged": [1, 1, 1, 1, 1, 0, 1, 0, 0, 1, 0, 0]}
)
model = smf.logit("emerged ~ depth_cm", data=seeds).fit(disp=False)
print(model.params["depth_cm"] < 0)
chances = model.predict(pd.DataFrame({"depth_cm": [1, 6]}))
print(chances[0] > 0.9, chances[1] < 0.2)
```

Output:

```text
True
True True
```

**Logistic regression** gives the probability of an outcome, such as a seedling emerging from a certain depth.

## Formula cheat sheet

| Formula | Meaning |
|---|---|
| `y ~ x` | A straight line |
| `y ~ C(group)` | Compare groups |
| `y ~ a + b` | Both, without an interaction |
| `y ~ a * b` | Both, with their interaction |
| `y ~ x + I(x**2)` | A curve |

> **Coming from R?** The formulas are almost the same as in `lm(y ~ a * b)`. Use `C(x)` where R uses `factor(x)`.

## Common mistakes

- Forgetting `C()` around block numbers. Block 4 isn't "twice" block 2.
- Interpreting main effects when there is a strong interaction.
- Saying that damage **causes** lower yield because of a regression. The experiment supports that, not the fitted line.

## Practical applications

The statistics section of a field-trial report.

## Exercises

**Level 1**

1. What does `*` mean in a formula?
2. Why write `C(block)`?

**Level 2**

3. Fit `height_cm ~ C(variety)` and print the R².
4. Run the same ANOVA for `bird_damage_pct`. Is there an interaction?

## Challenge

5. Fit yield against bird damage using only the plots **without** nets. Is the slope similar? What does that tell you?

## Summary

Write a formula, fit it, check the residuals, then interpret. Look at the interaction before the main effects.

## Further reading

- [Statsmodels: Fitting models using R-style formulas](https://www.statsmodels.org/stable/example_formulas.html)

[← Previous](06-scipy.md) | [Stage overview](../README.md) | [Next: SymPy →](08-sympy.md)

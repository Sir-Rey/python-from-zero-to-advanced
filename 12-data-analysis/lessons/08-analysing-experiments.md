# Lesson 8: Analysing experiments

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/08-analysing-experiments.ipynb)

## Learning objectives

- Match the test to the design.
- Analyse a randomised complete block trial.
- Report a result properly.

## Introduction

EDA suggested that nets help, and that variety C gains most. Could that be chance? A statistical model, matched to the design of the trial, gives the answer.

## The idea in plain English

Every field varies by itself. A test compares the difference you found (the **signal**) with that natural variation (the **noise**). A large signal in small noise is convincing.

## Why it matters

Wrong analysis of a good experiment wastes a season.

## Know your design

| Word | Meaning | In our trial |
|---|---|---|
| **Factor** | Something you vary | Variety, protection |
| **Treatment** | One combination | Variety A with a net |
| **Replicate** | An independent repeat | 4 for each treatment |
| **Block** | An area where conditions are similar | 4 blocks |
| **Experimental unit** | The thing that gets the treatment | A **plot**, not a plant |

### The pseudoreplication trap

```python
import numpy as np
import pandas as pd
from scipy import stats

rng = np.random.default_rng(0)
wrong = right = 0
for _ in range(500):
    plots = pd.DataFrame({"treatment": ["a"] * 4 + ["b"] * 4, "plot_effect": rng.normal(0, 5, 8)})
    leaves = plots.loc[plots.index.repeat(20)].copy()
    leaves["value"] = leaves["plot_effect"] + rng.normal(0, 1, len(leaves))
    plot_means = leaves.groupby([leaves.index, "treatment"])["value"].mean().reset_index("treatment")
    for data, name in [(leaves, "wrong"), (plot_means, "right")]:
        groups = [group["value"] for _, group in data.groupby("treatment")]
        significant = stats.ttest_ind(*groups).pvalue < 0.05
        wrong += significant and name == "wrong"
        right += significant and name == "right"
print("leaves as replicates: over half wrong:", wrong / 500 > 0.5)
print("plots as replicates: about 5% wrong:", 0.02 < right / 500 < 0.09)
```

Output:

```text
leaves as replicates: over half wrong: True
plots as replicates: about 5% wrong: True
```

In this simulation the treatments do **nothing**. Yet treating 20 leaves per plot as independent gives a "significant" result more than half the time. Leaves from one plot share its soil. **Average them first. Your n is the number of plots.**

## Which test?

| Design | Test |
|---|---|
| Two independent groups | Welch's t-test |
| The same units measured twice | Paired t-test |
| One factor with 3 or more levels | One-way ANOVA |
| One or more factors, in blocks | ANOVA with blocks |
| Counts in categories | Chi-squared |
| Yes or no | Logistic regression |
| Plots measured many times, or split plots | Mixed model (ask a statistician) |

## Analyse the trial

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

### Fit the model that matches the design

```python
import pandas as pd
import statsmodels.formula.api as smf
from statsmodels.stats.anova import anova_lm

trial = pd.read_csv("sorghum_trial.csv").dropna(subset=["yield_t_ha"])
model = smf.ols("yield_t_ha ~ C(block) + C(variety) * C(protection)", data=trial).fit()
table = anova_lm(model, typ=2)
print(int(table.loc["Residual", "df"]), "degrees of freedom left for the noise")
```

Output:

```text
14 degrees of freedom left for the noise
```

### Check the assumptions first

```python continue
from scipy import stats

print(f"normal residuals? p = {stats.shapiro(model.resid).pvalue:.2f}")
```

Output:

```text
normal residuals? p = 0.19
```

Also plot the residuals, as in Stage 11. If they fan out, try the logarithm of the yield.

### The interaction first

```python continue
row = table.loc["C(variety):C(protection)"]
print(f"F({row['df']:.0f}, 14) = {row['F']:.1f}, p < 0.001: {row['PR(>F)'] < 0.001}")
```

Output:

```text
F(2, 14) = 38.0, p < 0.001: True
```

The benefit of nets depends on the variety. So we compare nets **within each variety**.

### Simple effects

```python
import pandas as pd
from scipy import stats

trial = pd.read_csv("sorghum_trial.csv").dropna(subset=["yield_t_ha"])
for variety, group in trial.groupby("variety"):
    net = group.loc[group["protection"] == "net", "yield_t_ha"]
    none = group.loc[group["protection"] == "none", "yield_t_ha"]
    result = stats.ttest_ind(net, none)
    interval = result.confidence_interval()
    p = min(result.pvalue * 3, 1)
    print(
        f"{variety}: +{net.mean() - none.mean():.2f} t/ha "
        f"(95% CI {interval.low:.2f} to {interval.high:.2f}), p < 0.01: {p < 0.01}"
    )
```

Output:

```text
A: +1.22 t/ha (95% CI 0.96 to 1.49), p < 0.01: True
B: +0.65 t/ha (95% CI 0.42 to 0.88), p < 0.01: True
C: +1.92 t/ha (95% CI 1.66 to 2.19), p < 0.01: True
```

We did three tests, so we multiplied each p-value by 3. This **Bonferroni correction** keeps the overall risk of a false alarm near 5%. (For simplicity these tests ignore the blocks, which hardly differed.)

### How big is the effect?

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
means = trial.pivot_table(index="variety", columns="protection", values="yield_t_ha")
print(((means["net"] / means["none"] - 1) * 100).round().to_dict())
```

Output:

```text
{'A': 42.0, 'B': 19.0, 'C': 73.0}
```

A farmer asks "how much more?", not "what is p?".

### Report it

> Nets increased grain yield, but the benefit depended on the variety (interaction: F(2, 14) = 38.0, p < 0.001). Yield rose by 1.2 t/ha in variety A, 0.65 in B and 1.9 in C (all p < 0.01, t-tests with Bonferroni correction).

A good sentence has the direction, the size, the uncertainty and the test.

## More examples

### Paired by block

```python
import pandas as pd
from scipy import stats

trial = pd.read_csv("sorghum_trial.csv")
pairs = trial.pivot_table(index=["variety", "block"], columns="protection", values="yield_t_ha").dropna()
print(len(pairs), "pairs")
print(stats.ttest_rel(pairs["net"], pairs["none"]).pvalue < 0.001)
```

Output:

```text
11 pairs
True
```

### Germination counts

```python
from scipy import stats

table = [[90, 10], [78, 22], [85, 15]]
result = stats.chi2_contingency(table)
print(f"p = {result.pvalue:.3f}, smallest expected count {result.expected_freq.min():.1f}")
```

Output:

```text
p = 0.064, smallest expected count 15.7
```

Use counts, never percentages. Expected counts should be at least 5. For smaller 2 by 2 tables, use `stats.fisher_exact`.

### How many plots will I need?

```python
import numpy as np
from scipy import stats


def power(plots, difference, sd, runs=1000):
    """Estimate the chance of detecting a real difference."""
    rng = np.random.default_rng(1)
    control = rng.normal(0, sd, (runs, plots))
    treated = rng.normal(difference, sd, (runs, plots))
    return (stats.ttest_ind(control, treated, axis=1).pvalue < 0.05).mean()


for plots in [4, 8, 16]:
    print(f"{plots:>2} plots per treatment: {power(plots, difference=0.5, sd=0.4):.0%}")
```

Output:

```text
 4 plots per treatment: 32%
 8 plots per treatment: 65%
16 plots per treatment: 94%
```

**Power** is the chance of finding a difference that is really there. Aim for 80%. Work it out **before** planting, with an SD from earlier trials. Statsmodels' `TTestIndPower` does it with a formula.

### Randomise properly

```python
import itertools

import numpy as np

treatments = [f"{variety}-{net}" for variety, net in itertools.product("ABC", ["net", "none"])]
rng = np.random.default_rng(2026)
layout = {block: rng.permutation(treatments).tolist() for block in range(1, 5)}
print(len(layout), all(sorted(plots) == sorted(treatments) for plots in layout.values()))
```

Output:

```text
4 True
```

Every block contains every treatment once, in a random order. Print `layout` and take it to the field.

> **Coming from R?** The formula and `typ=2` match `car::Anova(lm(...))`. The `emmeans` package makes simple effects easier than anything in Python.

## Common mistakes

- Treating subsamples as replicates.
- Discussing main effects despite a strong interaction.
- Writing "no effect" when p is above 0.05. Say "we found no evidence of a difference", and show the interval.
- Choosing the analysis after seeing the results.

## Practical applications

Your own field trial. Show your design to a statistician **before** you plant.

## Exercises

**Level 1**

1. You measure 10 leaves on each of 4 plots per treatment. What is n?
2. Why look at the interaction first?

**Level 2**

3. Run the blocked ANOVA for `height_cm`. Do nets change the height?
4. How many plots per treatment would you need for 80% power, if the difference is 0.5 and the SD is 0.3?

## Challenge

5. Write the statistics paragraph and one results sentence for bird damage in this trial. Check the residuals. What do you notice about the spread in the two groups, and what could you do about it?

## Summary

Know your experimental unit, match the model to the design, check the residuals, start with the interaction, and report the size with its uncertainty.

## Further reading

- [Statsmodels: ANOVA](https://www.statsmodels.org/stable/anova.html)
- [ASA statement on p-values](https://doi.org/10.1080/00031305.2016.1154108)

[← Previous](07-exploratory-data-analysis.md) | [Stage overview](../README.md) | [Next: Reproducible workflows →](09-reproducible-workflows.md)

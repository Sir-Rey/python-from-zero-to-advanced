# Lesson 7: Exploratory data analysis

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/07-exploratory-data-analysis.ipynb)

## Learning objectives

- Explore a dataset step by step.
- Use charts to ask and answer questions.
- Separate exploring from confirming.

## Introduction

**Exploratory data analysis** (EDA) means getting to know your data with an open mind, mostly through charts. This lesson is one complete example.

## The idea in plain English

A detective walks through the scene before naming a suspect. They note what's there, what's odd and what's missing.

## Why it matters

EDA finds errors, suggests ideas and shows whether your planned test makes sense.

## The question

Do nets reduce bird damage in sorghum, and does it depend on the variety?

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

sns.set_theme(style="whitegrid", palette="colorblind")
trial = pd.read_csv("sorghum_trial.csv")
print(trial.shape, trial.isna().sum().sum())
```

Output:

```text
(24, 7) 3
```

## Step 1: one variable at a time

```python continue
fig, axes = plt.subplots(1, 3, figsize=(10, 3))
for ax, column in zip(axes, ["height_cm", "bird_damage_pct", "yield_t_ha"]):
    sns.histplot(trial[column], bins=10, ax=ax)
fig.tight_layout()
plt.show()
```

**What we see:** height has three humps. Damage and yield have two. Humps suggest that the data contains groups.

```python continue
near_zero = (trial["bird_damage_pct"] < 10).sum()
in_between = trial["bird_damage_pct"].between(10, 15).sum()
print(near_zero, "plots below 10%,", in_between, "between 10 and 15%")
```

Output:

```text
12 plots below 10%, 0 between 10 and 15%
```

There's a clear gap between low and high damage.

## Step 2: against the treatments

```python continue
fig, axes = plt.subplots(1, 2, figsize=(9, 3.5))
sns.stripplot(data=trial, x="protection", y="bird_damage_pct", hue="variety", ax=axes[0])
sns.stripplot(data=trial, x="variety", y="height_cm", ax=axes[1])
fig.tight_layout()
plt.show()
```

**What we see:** the two humps in damage are nets and no nets. The three humps in height are the varieties. The groups don't even overlap:

```python continue
damage = trial.groupby("protection")["bird_damage_pct"].agg(["min", "max"])
print(damage)
```

Output:

```text
             min   max
protection
net          2.0   8.0
none        16.0  44.0
```

The worst plot with a net (8%) is better than the best plot without one (16%).

## Step 3: combinations

```python continue
ax = sns.pointplot(data=trial, x="variety", y="yield_t_ha", hue="protection", errorbar="sd")
ax.set(xlabel="Variety", ylabel="Yield (t/ha)")
plt.show()

means = trial.pivot_table(index="variety", columns="protection", values="yield_t_ha")
print((means["net"] - means["none"]).round(2).to_dict())
```

Output:

```text
{'A': 1.23, 'B': 0.65, 'C': 1.92}
```

**What we see:** the lines aren't parallel. C gains three times as much from a net as B does.

## Step 4: relationships

```python continue
ax = sns.scatterplot(data=trial, x="bird_damage_pct", y="yield_t_ha", hue="variety", style="protection")
ax.set(xlabel="Bird damage (%)", ylabel="Yield (t/ha)")
plt.show()
print(round(trial["bird_damage_pct"].corr(trial["yield_t_ha"]), 2))
```

Output:

```text
-0.94
```

**What we see:** a steady fall in yield as damage rises. With nets, at very low damage, variety C yields most. So C seems to have the highest **potential**, and loses most of it to birds.

## Step 5: the design

Did the blocks differ?

```python continue
print(trial.groupby("block")["yield_t_ha"].mean().round(2).to_dict())
```

Output:

```text
{1: 3.58, 2: 3.65, 3: 3.52, 4: 3.58}
```

They're similar. (Block 4 lacks one plot.)

### Is one plot unusual?

```python continue
group_means = trial.groupby(["variety", "protection"])["yield_t_ha"].transform("mean")
trial["difference"] = (trial["yield_t_ha"] - group_means).abs()
print(trial.nlargest(2, "difference")[["plot", "variety", "protection", "yield_t_ha"]])
```

Output:

```text
    plot variety protection  yield_t_ha
16    17       C       none         2.4
12    13       A       none         2.7
```

The largest differences from the group mean are small, so there are no strange plots.

## Step 6: write down what you found

> 1. Damage was 16 to 44% without nets and 2 to 8% with them.
> 2. Nets raised yield in every variety, by about 0.65 t/ha in B, 1.2 in A and 1.9 in C.
> 3. The tallest variety (B) suffered least without nets. Height and variety can't be separated in this design.
> 4. Three values are missing. There are no obvious errors.
>
> **To test:** a variety by protection interaction on yield, with blocks.

## Exploring isn't confirming

If you search long enough, you'll find patterns in pure noise:

```python
import numpy as np
import pandas as pd

rng = np.random.default_rng(5)
noise = pd.DataFrame(rng.normal(size=(20, 30)))
correlations = noise.corr().abs().to_numpy()[np.triu_indices(30, k=1)]
print(len(correlations), "pairs, strongest:", correlations.max().round(2))
```

Output:

```text
435 pairs, strongest: 0.76
```

Among 435 pairs of random columns, at least one looks "strong". So use EDA to find ideas, and then test them with a plan you made **beforehand**, or with new data.

## A reusable EDA checklist

- [ ] What was the question, and what was the design?
- [ ] Number of rows, missing values and impossible values
- [ ] A chart of each variable
- [ ] Each result against each treatment
- [ ] Combinations of treatments
- [ ] Relationships between results, inside groups too
- [ ] Differences between blocks, dates and observers
- [ ] Unusual points
- [ ] A short written summary

> **Coming from R?** The steps are the same as with ggplot2 and dplyr.

## Common mistakes

- Making 40 charts and writing nothing down.
- Skipping EDA because you "already know" the data.
- Presenting a discovery from EDA as if it had been your hypothesis all along.

## Practical applications

The first day with any new dataset.

## Exercises

**Level 1**

1. What might two humps in a histogram mean?
2. Why shouldn't you test an idea on the same data that suggested it?

**Level 2**

3. Make a chart that shows whether bird damage differs between blocks for the plots without nets.
4. Explore Seaborn's penguin data (`sns.load_dataset("penguins")`, which needs the internet), using the checklist. Write three findings.

## Challenge

5. Find a public dataset on crops or weather. Do a full EDA in a notebook, and end with five sentences for someone who won't read the code.

## Summary

One variable, then treatments, combinations, relationships, design and outliers. Write down what you see, and confirm it separately.

## Further reading

- [Seaborn tutorial](https://seaborn.pydata.org/tutorial.html)

[← Previous](06-descriptive-statistics.md) | [Stage overview](../README.md) | [Next: Analysing experiments →](08-analysing-experiments.md)

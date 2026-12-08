# Project 15: Exploring a farm survey

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/15-farm-survey-eda.ipynb)

## Problem statement

An extension service surveyed 240 sorghum farms, and asks: "Which farms lose most to birds, and what seems to help?" Explore the data, and write a one-page brief. (The survey is simulated.)

## Learning objectives

- Run a full exploratory analysis on a larger dataset.
- Separate association from cause.
- Write for people who make decisions.

## Required concepts

Stage 12, above all Lessons 3, 6 and 7.

## Requirements

1. `load(path)` returns the farms and a list of notes. Set the one impossible farm size to missing (look for it).
2. `by_protection(farms)` returns n, the mean and the standard error of bird damage for each kind of protection.
3. `adjusted_effects(farms)` fits a regression of damage on protection, variety, distance to trees, farm size and sowing day, with districts as categories. It returns the estimated effects of `net` and `scaring`, compared with `none`.
4. Three charts: damage by protection, damage against distance to trees, and one of your own choice.
5. A brief of at most 300 words, with a section on **what this survey can't tell us**.

## Step-by-step guidance

1. Follow the checklist from Stage 12, Lesson 7.
2. Compare the raw difference with the adjusted one. Do farmers with nets also differ in other ways?
3. For the regression, use `C(protection, Treatment('none'))`, and the logarithm of the farm size.
4. Write the brief first as five bullet points, then as text.

Get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/farm_survey.csv"
urlretrieve(url, "farm_survey.csv")
```

| Column | Meaning |
|---|---|
| `area_ha` | Farm size |
| `sowing_day` | Days after 1 June |
| `trees_m` | Distance to the nearest trees |
| `protection` | `none`, `scaring` or `net` |
| `rain_mm` | Rain during the season |
| `bird_damage_pct`, `yield_t_ha` | Results |

## Expected output

Your `by_protection` table should show mean damage of roughly 25% with no protection, 15% with scaring and 2% with nets.

## Your program

```python exercise
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf


def load(path):
    """Return the farms and a list of notes."""
    # Replace this line with your code
    return None, []
```

## Testing

```python exercise
farms, notes = load("farm_survey.csv")
assert len(farms) == 240
assert farms["area_ha"].max() < 20
assert len(notes) >= 1
table = by_protection(farms).set_index("protection")
assert round(table.loc["none", "mean"]) == 25
assert round(table.loc["net", "mean"]) == 2
effects = adjusted_effects(farms)
assert -30 < effects["net"] < -18
assert -15 < effects["scaring"] < -6
print("All tests passed")
```

## Extension challenges

- Does the effect of scaring depend on distance to trees? Add an interaction.
- Estimate the grain lost to birds over all farms, in tonnes, with a bootstrap interval.
- Design a randomised trial that would answer what this survey can't.

[← Previous project](14-sequence-analysis.md) | [All projects](../README.md) | [Next project →](16-damage-risk-model.md)

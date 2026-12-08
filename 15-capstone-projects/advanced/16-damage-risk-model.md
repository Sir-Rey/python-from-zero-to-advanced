# Project 16: A bird damage risk model

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/16-damage-risk-model.ipynb)

## Problem statement

There are nets for only 40 farms. Before the season, the extension service wants to know **which farms are most at risk**. Build a model from last season's survey, and judge it by what matters: how many of the high-damage farms end up on the list?

## Learning objectives

- Turn a real decision into a machine learning problem.
- Avoid leakage from features and groups.
- Judge a model by its use.

## Required concepts

Stage 14, Lessons 1 to 4.

## Requirements

1. Predict whether a farm **without nets** will have more than 25% damage. Leave out farms that had nets.
2. Use only what's known **before** the season: farm size, variety, planned sowing day and distance to trees. Not rain, yield, or which protection was used.
3. `risk(farms)` returns a risk for every farm, from cross-validation with **districts kept together**.
4. `hits(truth, scores, places)` returns the share of all high-damage farms that are among the `places` highest scores.
5. Compare with two baselines: random choice, and "nearest to trees first".
6. Write a **model card**: purpose, data, performance, limits and who shouldn't use it.

## Step-by-step guidance

1. Prepare the data. Why would using `protection` be a problem here?
2. Build a pipeline with scaling, one-hot encoding and logistic regression.
3. Use `cross_val_predict` with `GroupKFold` and `method="predict_proba"`.
4. Only then try a random forest. Is it really better?

Get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/farm_survey.csv"
urlretrieve(url, "farm_survey.csv")
```

## Expected output

Your numbers will depend on your model. A useful model finds clearly more high-damage farms than random choice does.

## Your program

```python exercise
import numpy as np
import pandas as pd

FEATURES = ["area_ha", "variety", "sowing_day", "trees_m"]


def prepare(path):
    """Return farms without nets, with a column high_damage."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
farms = prepare("farm_survey.csv")
assert "net" not in set(farms["protection"])
assert farms["bird_damage_pct"].notna().all()
assert set(farms["high_damage"]) == {0, 1}
scores = risk(farms)
assert len(scores) == len(farms)
assert ((scores >= 0) & (scores <= 1)).all()
assert hits(np.array([1, 0, 1, 0]), np.array([0.9, 0.8, 0.2, 0.1]), places=2) == 0.5
random_share = 40 / len(farms)
assert hits(farms["high_damage"].to_numpy(), scores, places=40) > random_share + 0.08
print("All tests passed")
```

## Extension challenges

- How many farms would need a net to protect 80% of the high-damage farms?
- Is the list fair? Check whether small farms, or some districts, are always left out.
- Are the probabilities honest? Of the farms with a risk of about 70%, do about 70% have high damage? Look up `calibration_curve`.

[← Previous project](15-farm-survey-eda.md) | [All projects](../README.md) | [Next project →](17-unet-segmentation.md)

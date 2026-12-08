# Lesson 4: Improving models

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/04-improving-models.ipynb)

## Learning objectives

- Recognise underfitting and overfitting.
- Tune a model with cross-validation.
- Find out what a model relies on.

## Introduction

Your first model works, sort of. What now? More data? A bigger model? Different settings? Let the evidence decide.

## The idea in plain English

A student who learns one slogan fails the exam (**underfitting**). A student who memorises the textbook word for word also fails, when questions are phrased differently (**overfitting**). You want the one who understood.

| Training score | Validation score | Diagnosis | Try |
|---|---|---|---|
| Low | Low | Underfitting | A bigger model, better features |
| High | Low | Overfitting | More data, a simpler model |
| High | High | Good | Test it |

## Why it matters

It saves you from weeks of random changes.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/farm_survey.csv"
urlretrieve(url, "farm_survey.csv")
```

```python
import pandas as pd

farms = pd.read_csv("farm_survey.csv").dropna(subset=["bird_damage_pct"])
farms = farms[farms["area_ha"] < 20]
features = pd.get_dummies(farms[["area_ha", "sowing_day", "trees_m", "rain_mm", "variety", "protection"]])
severe = (farms["bird_damage_pct"] > 25).astype(int)
print(features.shape, severe.mean().round(2))
```

Output:

```text
(230, 10) 0.31
```

The question: which farms will lose more than 25% of their grain to birds? We dropped one farm whose area of 31 ha is clearly a typing mistake.

## See overfitting

```python continue
from sklearn.model_selection import GroupKFold, cross_validate
from sklearn.tree import DecisionTreeClassifier

folds = GroupKFold(6)
for depth in [1, 3, 5, None]:
    result = cross_validate(
        DecisionTreeClassifier(max_depth=depth, random_state=0), features, severe,
        groups=farms["district"], cv=folds, scoring="roc_auc", return_train_score=True,
    )
    print(f"depth {depth}: train {result['train_score'].mean():.2f}, validation {result['test_score'].mean():.2f}")
```

Output:

```text
depth 1: train 0.73, validation 0.73
depth 3: train 0.88, validation 0.75
depth 5: train 0.96, validation 0.74
depth None: train 1.00, validation 0.65
```

Without a limit, the tree is perfect on its training data and worse on new districts.

## Compare models

```python continue
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

models = {
    "baseline": DummyClassifier(),
    "logistic": make_pipeline(StandardScaler(), LogisticRegression()),
    "forest": RandomForestClassifier(min_samples_leaf=3, random_state=0),
}
for name, model in models.items():
    scores = cross_val_score(model, features, severe, groups=farms["district"], cv=folds, scoring="roc_auc")
    print(f"{name:<9} {scores.mean():.2f} (from {scores.min():.2f} to {scores.max():.2f})")
```

Output:

```text
baseline  0.50 (from 0.50 to 0.50)
logistic  0.88 (from 0.83 to 0.98)
forest    0.87 (from 0.80 to 0.96)
```

Try a simple model first. Here, plain logistic regression does very well. The range shows how much the score varies between groups of districts.

## Tune the settings

Settings that you choose before training, such as the depth of a tree, are called **hyperparameters**.

```python continue
from sklearn.model_selection import GridSearchCV

search = GridSearchCV(
    RandomForestClassifier(random_state=0),
    {"min_samples_leaf": [1, 5, 20], "n_estimators": [100]},
    cv=folds, scoring="roc_auc",
)
search.fit(features, severe, groups=farms["district"])
print(sorted(search.best_params_), len(search.cv_results_["params"]), "combinations tried")
```

Output:

```text
['min_samples_leaf', 'n_estimators'] 3 combinations tried
```

`search.best_params_` has the best settings. Tuning usually brings a small gain. Better data brings a larger one.

## What does the model rely on?

```python continue
from sklearn.inspection import permutation_importance

forest = RandomForestClassifier(min_samples_leaf=3, random_state=0).fit(features, severe)
importance = permutation_importance(forest, features, severe, scoring="roc_auc", n_repeats=5, random_state=0)
ranking = pd.Series(importance.importances_mean, features.columns).sort_values(ascending=False)
print(ranking.index[:3].tolist())
```

Output:

```text
['trees_m', 'protection_none', 'area_ha']
```

**Permutation importance** shuffles one column at a time. If the score drops a lot, the model needed that column. For simplicity we measured it on the training data. On held-out data it is more trustworthy.

Remember that important for **prediction** doesn't mean it **causes** damage.

### How does it use distance to trees?

```python continue
logistic = make_pipeline(StandardScaler(), LogisticRegression()).fit(features, severe)
typical = features.median().to_frame().T
typical[["variety_A", "variety_B", "variety_C"]] = [True, False, False]
typical[["protection_net", "protection_none", "protection_scaring"]] = [False, True, False]
for distance in [20, 200, 500]:
    typical["trees_m"] = distance
    print(distance, "m:", f"{logistic.predict_proba(typical.astype(float))[0, 1]:.0%}")
```

Output:

```text
20 m: 86%
200 m: 54%
500 m: 7%
```

For a typical farm with variety A and no protection, the risk falls with distance from trees, where birds roost.

## More data?

```python continue
from sklearn.model_selection import learning_curve

sizes, _, validation = learning_curve(
    models["logistic"], features, severe, groups=farms["district"], cv=folds, scoring="roc_auc",
    train_sizes=[0.2, 0.5, 1.0], shuffle=True, random_state=0,
)
print(validation.mean(axis=1)[-1] >= validation.mean(axis=1)[0])
```

Output:

```text
True
```

Plot `sizes` against the scores. If the line is still climbing, collect more.

## A rare class

```python
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import recall_score

rng = np.random.default_rng(0)
X = np.r_[rng.normal(0, 1, (950, 1)), rng.normal(1.5, 1, (50, 1))]
y = np.array([0] * 950 + [1] * 50)
for weight in [None, "balanced"]:
    model = LogisticRegression(class_weight=weight).fit(X, y)
    print(weight, round(recall_score(y, model.predict(X)), 2))
```

Output:

```text
None 0.04
balanced 0.8
```

`class_weight="balanced"` makes mistakes on the rare class count more. Recall rises, and so do false alarms.

## Save a model

```python
import joblib
from sklearn.linear_model import LinearRegression

model = LinearRegression().fit([[1], [2]], [10, 20])
joblib.dump(model, "model.joblib")
print(joblib.load("model.joblib").predict([[3]]).round().tolist())
```

Output:

```text
[30.0]
```

Write down the scikit-learn version too. **Never load a model file from someone you don't trust**: it can run hidden code.

## Where to spend your time

1. Fix wrong labels.
2. Collect more varied examples.
3. Think of better features.
4. Try other models.
5. Tune settings.

Most beginners do this list backwards.

> **Coming from R?** `tune_grid()` is `GridSearchCV`, and the `vip` package shows importance.

## Common mistakes

- Tuning on the test set.
- Reading importance as cause.
- Adding complexity before checking the labels.

## Practical applications

Warning the farms that are most at risk before the grain fills.

## Exercises

**Level 1**

1. Training score 0.99, validation score 0.70. What's the problem?
2. What is a hyperparameter?

**Level 2**

3. Compare the models using recall instead of AUC.
4. Remove `protection` from the features. How much does the score drop?

## Challenge

5. Predict the percentage of damage (regression) with a random forest and with ridge regression. Which has the lower MAE across districts? Where does each one fail?

## Summary

Compare training and validation scores to diagnose. Try simple models first, tune last, and check what the model relies on.

## Further reading

- [scikit-learn: Tuning hyperparameters](https://scikit-learn.org/stable/modules/grid_search.html)

[← Previous](03-evaluating-models.md) | [Stage overview](../README.md) | [Next: From images to features →](05-images-to-features.md)

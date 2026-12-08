# Lesson 2: Preparing data

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/02-preparing-data.ipynb)

## Learning objectives

- Split data into training, validation and test sets.
- Keep related samples together.
- Build a pipeline that prevents leakage.

## Introduction

A student's model scores 98%. On next season's photos, it scores 60%. What went wrong? Usually the split: photos of the **same plant** were in both the training and the test set.

## The idea in plain English

If some exam questions were also in the practice book, a high mark proves nothing. **Leakage** means that information from the test sneaks into the training.

| Set | Used for | Like |
|---|---|---|
| Training (about 70%) | Learning | The textbook |
| Validation (about 15%) | Choosing between models | Mock exams |
| Test (about 15%) | One final judgement | The real exam |

## Why it matters

This is the most common serious mistake in applied machine learning, published papers included.

## A simple split

```python
import numpy as np
from sklearn.model_selection import train_test_split

X = np.arange(100).reshape(100, 1)
y = np.array([0] * 80 + [1] * 20)
X_rest, X_test, y_rest, y_test = train_test_split(X, y, test_size=0.15, stratify=y, random_state=1)
X_train, X_val, y_train, y_val = train_test_split(X_rest, y_rest, test_size=15, stratify=y_rest, random_state=1)
print(len(X_train), len(X_val), len(X_test))
print(y_train.mean().round(2), y_test.mean().round(2))
```

Output:

```text
70 15 15
0.2 0.2
```

`stratify` keeps 20% damaged in every part.

## Groups: the important part

Suppose you take 10 photos of each of 20 plants. They aren't 200 independent examples.

```python
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import GroupKFold, KFold, cross_val_score

rng = np.random.default_rng(0)
plants = np.repeat(np.arange(20), 10)
appearance = rng.normal(size=(20, 5))[plants] + rng.normal(0, 0.1, (200, 5))
label = rng.permutation([0, 1] * 10)[plants]

model = RandomForestClassifier(random_state=0)
mixed = cross_val_score(model, appearance, label, cv=KFold(5, shuffle=True, random_state=0)).mean()
grouped = cross_val_score(model, appearance, label, cv=GroupKFold(5), groups=plants).mean()
print("photos mixed:", mixed > 0.95)
print("plants kept together:", grouped < 0.75)
```

Output:

```text
photos mixed: True
plants kept together: True
```

The labels here are **random**: there is nothing to learn. Yet with mixed photos the model looks nearly perfect, because it recognises each plant. When whole plants are kept together, the truth comes out.

**Rule: split by the thing you want to generalise to.** New plants? Split by plant. New farms? Split by farm.

### Split by group

```python
import numpy as np
from sklearn.model_selection import GroupShuffleSplit

plants = np.repeat(np.arange(10), 4)
splitter = GroupShuffleSplit(n_splits=1, test_size=0.3, random_state=0)
train, test = next(splitter.split(plants, groups=plants))
print(len(set(plants[train]) & set(plants[test])), "plants in both sets")
```

Output:

```text
0 plants in both sets
```

### From file names

```python
from sklearn.model_selection import GroupShuffleSplit

files = [f"plot{plot}_panicle{panicle}_{n}.jpg" for plot in [1, 2, 3, 4, 5] for panicle in [1, 2] for n in [1, 2]]
plots = [name.split("_")[0] for name in files]
train, test = next(GroupShuffleSplit(1, test_size=0.2, random_state=1).split(files, groups=plots))
print(len(files), len(train), len(test), len({plots[i] for i in test}))
```

Output:

```text
20 16 4 1
```

Good file names make this easy.

## Features

### Scale

```python
import numpy as np
from sklearn.preprocessing import StandardScaler

train = np.array([[100.0], [200.0], [300.0]])
test = np.array([[200.0], [400.0]])
scaler = StandardScaler().fit(train)
print(scaler.transform(test).round(2).ravel().tolist())
```

Output:

```text
[0.0, 2.45]
```

The scaler learns the mean from the **training** data only. If you scaled everything first, the test data would leak in.

### Categories and gaps

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

data = pd.DataFrame({"area": [1.0, None, 3.0], "variety": ["A", "B", "A"]})
prepare = ColumnTransformer(
    [
        ("numbers", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()), ["area"]),
        ("categories", OneHotEncoder(handle_unknown="ignore"), ["variety"]),
    ]
)
print(prepare.fit_transform(data).round(2).tolist())
```

Output:

```text
[[-1.22, 1.0, 0.0], [0.0, 0.0, 1.0], [1.22, 1.0, 0.0]]
```

**One-hot encoding** turns a category into columns of 0 and 1: A becomes `1, 0`, and B becomes `0, 1`. `handle_unknown="ignore"` copes with a new variety later.

### All together on a farm survey

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/farm_survey.csv"
urlretrieve(url, "farm_survey.csv")
```

```python
import pandas as pd
from sklearn.compose import make_column_transformer
from sklearn.impute import SimpleImputer
from sklearn.linear_model import Ridge
from sklearn.model_selection import GroupKFold, cross_val_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

farms = pd.read_csv("farm_survey.csv").dropna(subset=["bird_damage_pct"])
numbers = ["area_ha", "sowing_day", "trees_m", "rain_mm"]
categories = ["variety", "protection"]
prepare = make_column_transformer(
    (make_pipeline(SimpleImputer(), StandardScaler()), numbers), (OneHotEncoder(), categories)
)
model = make_pipeline(prepare, Ridge())
scores = cross_val_score(
    model, farms[numbers + categories], farms["bird_damage_pct"], groups=farms["district"], cv=GroupKFold(4),
    scoring="neg_mean_absolute_error",
)
print(f"typical error: {-scores.mean():.1f} percentage points")
```

Output:

```text
typical error: 5.8 percentage points
```

The whole pipeline is trained again inside each fold, so nothing leaks. Splitting by district tells us how well it would work in a **new** district. This survey is simulated.

## Leaks to watch for

| Leak | Example |
|---|---|
| The same object on both sides | Photos of one plant in training and test |
| Processing before the split | Scaling, filling gaps or choosing features with all the data |
| A feature from the future | Using harvest weight to predict harvest |
| A clue about the label | All damaged plants were photographed on a blue table |

### A clue in the background

```python
import numpy as np
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(1)
label = np.repeat([0, 1], 50)
background = label * 100 + rng.normal(0, 5, 100)
leaf = label * 2 + rng.normal(0, 5, 100)
model = DecisionTreeClassifier(max_depth=1).fit(np.c_[leaf, background], label)
print("uses the", ["leaf", "background"][int(np.argmax(model.feature_importances_))])
```

Output:

```text
uses the background
```

Given the choice, a model takes the easiest clue. Photograph healthy and damaged plants in the **same** way, mixed over the day.

## How much data?

There's no fixed number. Draw a learning curve: train on 25%, 50% and 100% of your data. If the score is still rising, more data will help.

> **Coming from R?** `rsample::group_vfold_cv()` is `GroupKFold`.

## Common mistakes

- Looking at the test set again and again. Each look uses it up.
- Augmenting images **before** splitting, so that copies land on both sides.
- Collecting all of one class on one day.

## Practical applications

Planning your photo collection. Decide on the split **before** you go to the field.

## Exercises

**Level 1**

1. What is the validation set for?
2. You have 5 photos of each of 100 panicles from 10 plots. How would you split, if the model will be used on new fields?

**Level 2**

3. Split the farm survey by district, with three districts in the test set. Check that no district is in both.
4. Encode the `protection` column with `OneHotEncoder`. How many columns do you get?

## Challenge

5. Write `check_split(train, test)` for two lists of image names like those above. It should raise an error if a plot or a file appears in both.

## Summary

Split first, by the group you want to generalise to. Put every processing step in a pipeline. Touch the test set once.

## Further reading

- [scikit-learn: Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html)

[← Previous](01-what-is-machine-learning.md) | [Stage overview](../README.md) | [Next: Evaluating models →](03-evaluating-models.md)

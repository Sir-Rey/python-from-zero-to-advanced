# Lesson 9: scikit-learn

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/09-scikit-learn.ipynb)

## Learning objectives

- Follow the fit, predict and score pattern.
- Split data into training and test sets.
- Compare two models.

## At a glance

| | |
|---|---|
| **What it is** | Machine learning for tables of data |
| **Why it exists** | Every method used to have its own awkward interface. Here they all work alike |
| **Install** | `python -m pip install scikit-learn` |
| **Import** | `from sklearn.... import ...` |
| **Main object** | The model, with `fit` and `predict` |
| **Limits** | Not for deep learning. Use PyTorch for that (Stage 14) |
| **Use it when** | You want to **predict** something from a table |

## The idea in plain English

You show a student many solved examples (**fit**), then give them new questions (**predict**), and mark the answers (**score**). To be fair, the exam must contain questions the student hasn't seen.

## Why it matters

Statsmodels asks "why?". Scikit-learn asks "what will happen next?".

## The pattern

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

flowers = load_iris()
X_train, X_test, y_train, y_test = train_test_split(
    flowers.data, flowers.target, test_size=0.3, random_state=1, stratify=flowers.target
)
model = DecisionTreeClassifier(max_depth=3, random_state=1)
model.fit(X_train, y_train)
print(X_train.shape, X_test.shape)
print(model.score(X_test, y_test) > 0.9)
```

Output:

```text
(105, 4) (45, 4)
True
```

**Line by line:** the iris data has 150 flowers with 4 measurements each. `X` holds the measurements, called **features**. `y` holds the species, called **labels**. We keep 30% for the exam. `stratify` keeps the same mix of species in both parts. `fit` learns, and `score` gives the share of correct answers.

### Predict a new flower

```python continue
new_flower = [[5.0, 3.4, 1.5, 0.2]]
print(flowers.target_names[model.predict(new_flower)[0]])
```

Output:

```text
setosa
```

The double brackets mean "a list of flowers", here with one flower.

### What did it learn?

```python continue
from sklearn.tree import export_text

print(export_text(model, feature_names=list(flowers.feature_names), max_depth=1))
```

Output:

```text
|--- petal width (cm) <= 0.75
|   |--- class: 0
|--- petal width (cm) >  0.75
|   |--- petal length (cm) <= 4.75
|   |   |--- class: 1
|   |--- petal length (cm) >  4.75
|   |   |--- truncated branch of depth 2
```

It chose the questions by itself. Remember the decision tree from Stage 09?

## Change the model in one line

```python continue
from sklearn.ensemble import RandomForestClassifier
from sklearn.neighbors import KNeighborsClassifier

for candidate in [KNeighborsClassifier(), RandomForestClassifier(random_state=1)]:
    candidate.fit(X_train, y_train)
    print(type(candidate).__name__, candidate.score(X_test, y_test) > 0.9)
```

Output:

```text
KNeighborsClassifier True
RandomForestClassifier True
```

The same `fit` and `score` every time. That's polymorphism from Stage 07.

## More examples

### Why the test set matters

```python
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

rng = np.random.default_rng(0)
X = rng.normal(size=(200, 5))
y = rng.integers(0, 2, 200)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0)
model = DecisionTreeClassifier(random_state=0).fit(X_train, y_train)
print("training:", model.score(X_train, y_train))
print("test is near chance:", 0.3 < model.score(X_test, y_test) < 0.7)
```

Output:

```text
training: 1.0
test is near chance: True
```

The labels here are pure coin flips, so there's nothing to learn. Still, the model scores 100% on its training data, because it memorised it. This is called **overfitting**. Only the test set tells the truth.

### Predict a number

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd
from sklearn.linear_model import LinearRegression

trial = pd.read_csv("sorghum_trial.csv").dropna()
model = LinearRegression().fit(trial[["bird_damage_pct"]], trial["yield_t_ha"])
print(round(model.coef_[0], 3), round(model.intercept_, 2))
print(model.predict(pd.DataFrame({"bird_damage_pct": [10]})).round(2).tolist())
```

Output:

```text
-0.048 4.47
[4.0]
```

Predicting a number is **regression**, and predicting a category is **classification**.

### Several exams

```python
from sklearn.datasets import load_iris
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier

scores = cross_val_score(KNeighborsClassifier(), *load_iris(return_X_y=True), cv=5)
print(len(scores), scores.mean() > 0.9)
```

Output:

```text
5 True
```

**Cross-validation** splits the data into 5 parts and uses each one once as the exam. With small datasets, it's more reliable than a single split.

### Scale, then model

```python
from sklearn.datasets import load_wine
from sklearn.model_selection import cross_val_score
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_wine(return_X_y=True)
plain = cross_val_score(KNeighborsClassifier(), X, y).mean()
scaled = cross_val_score(make_pipeline(StandardScaler(), KNeighborsClassifier()), X, y).mean()
print(f"plain {plain:.2f}, scaled {scaled:.2f}")
```

Output:

```text
plain 0.69, scaled 0.95
```

One feature is measured in thousands and others in fractions. Scaling gives them an equal say. A **pipeline** chains the steps together.

### Find groups without labels

```python
import numpy as np
from sklearn.cluster import KMeans

plants = np.array([[150, 20], [152, 22], [149, 21], [90, 8], [88, 9], [92, 7]])
groups = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(plants)
print(len(set(groups[:3])), len(set(groups[3:])), groups[0] != groups[3])
```

Output:

```text
1 1 True
```

**Clustering** found the tall and the short plants without being told. That is **unsupervised** learning.

### Where does it go wrong?

```python
from sklearn.metrics import confusion_matrix

truth = ["damaged", "damaged", "healthy", "healthy", "healthy", "damaged"]
guess = ["damaged", "healthy", "healthy", "healthy", "damaged", "damaged"]
print(confusion_matrix(truth, guess, labels=["damaged", "healthy"]))
```

Output:

```text
[[2 1]
 [1 2]]
```

Rows are the truth, and columns are the guesses. The top right shows 1 damaged sample that was missed.

> **Coming from R?** It plays the part of `caret` or `tidymodels`.

## Common mistakes

- Testing on the training data.
- Scaling or selecting features using **all** the data before splitting. Put those steps in a pipeline.
- Judging by accuracy alone when one class is rare.

## Practical applications

Predicting disease risk from weather, or sorting seeds by measurements. Stage 14 goes further.

## Exercises

**Level 1**

1. What are features and labels?
2. Why do we need a test set?

**Level 2**

3. Train a random forest on `load_wine`, and print its cross-validated accuracy.
4. Try `max_depth` values from 1 to 10 for a decision tree on the wine data. Which gives the best cross-validated score?

## Challenge

5. Predict yield in the sorghum trial from height, damage and variety. You'll need `pd.get_dummies` for the variety. Use cross-validation. Why should you be careful with 21 plots?

## Summary

Split, fit, predict, score. Never judge a model on data it has already seen.

## Further reading

- [scikit-learn: Getting started](https://scikit-learn.org/stable/getting_started.html)

[← Previous](08-sympy.md) | [Stage overview](../README.md) | [Next: Pillow →](10-pillow.md)

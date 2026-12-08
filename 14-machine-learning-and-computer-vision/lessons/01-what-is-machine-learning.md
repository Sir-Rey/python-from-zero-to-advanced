# Lesson 1: What machine learning is

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/01-what-is-machine-learning.ipynb)

## Learning objectives

- Explain how machine learning differs from normal programming.
- Tell supervised from unsupervised learning.
- Decide whether you need it.

## Introduction

How would you write rules to recognise a damaged panicle in any photo, in any light? You'd never finish. But you can easily **show** hundreds of examples. Machine learning turns examples into rules.

## The idea in plain English

```text
Normal programming:   rules + data     ->  answers
Machine learning:     answers + data   ->  rules
```

A child learns "dog" from examples, not from a definition. A model does something similar: it adjusts numbers until its answers match the examples.

| Kind | You give it | It finds | Example |
|---|---|---|---|
| **Supervised: classification** | Examples with categories | The category of new cases | Healthy or damaged |
| **Supervised: regression** | Examples with numbers | A number for new cases | Percentage of damage |
| **Unsupervised** | Examples without answers | Groups or patterns | Types of farm |

## Why it matters

It makes it possible to measure things in thousands of photos that no one has time to score by hand.

## Rules by hand

```python
import numpy as np

brownness = np.array([0.1, 0.2, 0.3, 0.6, 0.7, 0.9])
damaged = np.array([0, 0, 0, 1, 1, 1])


def accuracy(limit):
    return ((brownness > limit) == damaged).mean()


print(accuracy(0.8).round(2), accuracy(0.5))
```

Output:

```text
0.67 1.0
```

You could guess a limit...

### Let the computer search

```python continue
limits = np.linspace(0, 1, 101)
scores = [accuracy(limit) for limit in limits]
best = limits[np.argmax(scores)]
print(round(best, 2), max(scores))
```

Output:

```text
0.3 1.0
```

...or let the computer try them all and keep the best. **That is machine learning**: searching for the numbers that fit the examples best. Larger models have millions of numbers and cleverer searches, but the idea is the same.

## Supervised: classification

```python
from sklearn.tree import DecisionTreeClassifier

# height (cm), brown area (%)
X = [[150, 2], [148, 5], [152, 1], [149, 30], [151, 45], [147, 38]]
y = ["healthy", "healthy", "healthy", "damaged", "damaged", "damaged"]
model = DecisionTreeClassifier(random_state=0).fit(X, y)
print(model.predict([[150, 40], [150, 3]]).tolist())
print(model.feature_importances_.tolist())
```

Output:

```text
['damaged', 'healthy']
[0.0, 1.0]
```

It discovered by itself that height doesn't matter here.

## Supervised: regression

```python
import numpy as np
from sklearn.linear_model import LinearRegression

days = np.array([[10], [20], [30], [40]])
height = np.array([12, 30, 52, 70])
model = LinearRegression().fit(days, height)
print(model.predict([[25]]).round(1).tolist(), model.predict([[200]]).round().tolist())
```

Output:

```text
[41.0] [384.0]
```

Day 25 is sensible. Day 200 gives a plant almost 4 m tall. **Models only know the range they have seen.**

## Unsupervised

```python
import numpy as np
from sklearn.cluster import KMeans

farms = np.array([[0.5, 1], [0.7, 1], [0.6, 2], [8, 12], [9, 15], [10, 11]])
groups = KMeans(n_clusters=2, n_init=10, random_state=0).fit_predict(farms)
print(len(set(groups[:3])), len(set(groups[3:])))
```

Output:

```text
1 1
```

It separated small from large farms without being told what to look for. **You** must decide whether the groups mean anything.

## Always beat a simple baseline

```python
from sklearn.dummy import DummyClassifier

X = [[0]] * 100
y = ["healthy"] * 90 + ["damaged"] * 10
lazy = DummyClassifier(strategy="most_frequent").fit(X, y)
print(lazy.score(X, y))
```

Output:

```text
0.9
```

This "model" always says healthy, and is 90% accurate. A real model with 91% has learnt almost nothing. Always ask what the laziest possible answer would score.

## Memorising isn't learning

```python
from sklearn.neighbors import KNeighborsClassifier

X = [[1], [2], [3], [4], [5], [6]]
y = [0, 1, 0, 1, 0, 1]
model = KNeighborsClassifier(n_neighbors=1).fit(X, y)
print(model.score(X, y), model.predict([[7]]).tolist())
```

Output:

```text
1.0 [1]
```

It scores 100% on what it has seen, because it looks up the nearest example. The rule (odd or even) was never learnt: 7 is odd, so the answer should be 0.

## The workflow

1. **Question:** what exactly should be predicted, and who will use it?
2. **Data:** examples like those the model will meet later
3. **Split:** keep a test set aside
4. **Baseline**
5. **Train** a simple model, then better ones
6. **Evaluate**, and look at the mistakes
7. **Use** it, and keep checking it

## Do you need machine learning?

| Situation | Better choice |
|---|---|
| You can write the rule | Normal code |
| You want to know **why** | Statistics (Stage 12) |
| You have 20 examples | Collect more, or measure by hand |
| Many examples, and rules that are hard to describe | **Machine learning** |

> **Coming from R?** `tidymodels` covers the same ground.

## Common mistakes

- Starting with a neural network when a threshold would do.
- Judging on the training data.
- Expecting a model trained on one farm, phone or season to work everywhere.

## Practical applications

Grading seeds, forecasting disease risk and scoring bird damage from photos.

## Exercises

**Level 1**

1. Classification or regression? (a) Yield in t/ha, (b) species of a weed, (c) whether it will rain.
2. What is a baseline?

**Level 2**

3. Add the point 0.55 (healthy) and 0.45 (damaged) to the brownness example. What is the best possible accuracy now? Why isn't it 100%?
4. List three things about your photos that could differ between seasons.

## Challenge

5. Describe a machine learning project from your own field in five sentences: question, data, labels, baseline and how you'd judge success.

## Summary

Machine learning finds rules from examples. Compare with a baseline, test on new data, and use it only when simple rules fail.

## Further reading

- [Google: Introduction to machine learning](https://developers.google.com/machine-learning/intro-to-ml)

[Stage overview](../README.md) | [Next: Preparing data →](02-preparing-data.md)

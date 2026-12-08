# Lesson 3: Evaluating models

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/14-machine-learning-and-computer-vision/03-evaluating-models.ipynb)

## Learning objectives

- Read a confusion matrix.
- Choose between precision, recall and F1.
- Evaluate predictions of numbers.

## Introduction

"My model is 95% accurate" sounds great. If only 5% of plants are diseased, a model that always says "healthy" is just as accurate, and completely useless.

## The idea in plain English

A smoke alarm can fail in two ways: it rings for burnt toast (a **false alarm**), or it stays silent in a fire (a **miss**). They aren't equally bad. One number can't tell you both.

## Why it matters

The right measure depends on what a mistake costs.

## The confusion matrix

```python
import numpy as np
from sklearn.metrics import confusion_matrix

truth = np.array([1, 1, 1, 1, 0, 0, 0, 0, 0, 0])
guess = np.array([1, 1, 1, 0, 1, 1, 0, 0, 0, 0])
print(confusion_matrix(truth, guess))
```

Output:

```text
[[4 2]
 [1 3]]
```

With 1 for damaged:

| | Said healthy | Said damaged |
|---|---|---|
| **Really healthy** | 4 correct | 2 false alarms |
| **Really damaged** | 1 miss | 3 found |

### Precision and recall

```python continue
from sklearn.metrics import f1_score, precision_score, recall_score

print("precision", precision_score(truth, guess))
print("recall   ", recall_score(truth, guess))
print("F1       ", round(f1_score(truth, guess), 3))
```

Output:

```text
precision 0.6
recall    0.75
F1        0.667
```

- **Precision:** when it says "damaged", how often is it right? 3 of 5.
- **Recall:** of all damaged plants, how many did it find? 3 of 4.
- **F1** combines the two, and is low if either is low.

### By hand

```python continue
found = ((guess == 1) & (truth == 1)).sum()
print(found / (guess == 1).sum(), found / (truth == 1).sum())
```

Output:

```text
0.6 0.75
```

### Which matters more?

| Situation | Focus on |
|---|---|
| Detecting a dangerous new disease | Recall: don't miss any |
| Deciding which trees to cut down | Precision: don't destroy healthy ones |
| A general comparison | F1 |

## Accuracy can mislead

```python
import numpy as np
from sklearn.metrics import accuracy_score, balanced_accuracy_score, recall_score

truth = np.array([0] * 95 + [1] * 5)
lazy = np.zeros(100, dtype=int)
print(accuracy_score(truth, lazy), recall_score(truth, lazy), balanced_accuracy_score(truth, lazy))
```

Output:

```text
0.95 0.0 0.5
```

**Balanced accuracy** averages the recall of each class, so laziness scores only 0.5.

## Move the threshold

Most models give a probability. You decide where "damaged" begins.

```python
import numpy as np
from sklearn.metrics import precision_score, recall_score

truth = np.array([0, 0, 0, 0, 1, 0, 1, 1, 1, 1])
chance = np.array([0.05, 0.1, 0.2, 0.35, 0.4, 0.55, 0.6, 0.7, 0.8, 0.95])
for limit in [0.3, 0.5, 0.65]:
    guess = chance > limit
    print(limit, round(precision_score(truth, guess), 2), round(recall_score(truth, guess), 2))
```

Output:

```text
0.3 0.71 1.0
0.5 0.8 0.8
0.65 1.0 0.6
```

A low threshold finds everything, with more false alarms. A high one is careful, but misses some. Choose it on the **validation** set.

### One number for all thresholds

```python continue
from sklearn.metrics import roc_auc_score

print(round(roc_auc_score(truth, chance), 2))
```

Output:

```text
0.96
```

**AUC** is the chance that a random damaged plant gets a higher score than a random healthy one. 0.5 is guessing, and 1 is perfect.

## More than two classes

```python
from sklearn.metrics import classification_report

truth = ["rust", "rust", "birds", "birds", "healthy", "healthy", "healthy"]
guess = ["rust", "birds", "birds", "birds", "healthy", "healthy", "rust"]
report = classification_report(truth, guess, output_dict=True)
for name in ["birds", "healthy", "rust"]:
    print(name, round(report[name]["precision"], 2), round(report[name]["recall"], 2))
```

Output:

```text
birds 0.67 1.0
healthy 1.0 0.67
rust 0.5 0.5
```

`print(classification_report(truth, guess))` shows the whole table.

## Predicting numbers

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, r2_score, root_mean_squared_error

truth = np.array([10, 20, 30, 40])
guess = np.array([12, 18, 33, 30])
print("MAE ", mean_absolute_error(truth, guess))
print("RMSE", round(root_mean_squared_error(truth, guess), 2))
print("R2  ", round(r2_score(truth, guess), 2))
```

Output:

```text
MAE  4.25
RMSE 5.41
R2   0.77
```

- **MAE:** the average error, in the same units as your data
- **RMSE:** like MAE, but punishes big errors more
- **R²:** 1 is perfect, and 0 is no better than always predicting the mean

### Is it always too low?

```python continue
print("bias", (guess - truth).mean())
```

Output:

```text
bias -1.75
```

On average it guesses 1.75 too low. A correlation would never show that. When you compare a model with hand measurements, report the bias and plot the differences.

## Agreement between people

```python
from sklearn.metrics import cohen_kappa_score

ama = [0, 0, 1, 1, 1, 0, 1, 0]
kofi = [0, 0, 1, 1, 0, 0, 1, 1]
print(cohen_kappa_score(ama, kofi))
```

Output:

```text
0.5
```

They agree on 6 of 8 panicles. **Kappa** removes the agreement you'd expect by luck: 0 is luck, and 1 is perfect. If two experts only reach 0.5, don't expect a model to do better. **Measure this before you train anything.**

## How sure is the score?

```python
import numpy as np

rng = np.random.default_rng(0)
correct = np.array([1] * 42 + [0] * 8)
scores = [rng.choice(correct, len(correct)).mean() for _ in range(2000)]
low, high = np.percentile(scores, [2.5, 97.5])
print(f"accuracy {correct.mean():.2f}, 95% interval {low:.2f} to {high:.2f}")
```

Output:

```text
accuracy 0.84, 95% interval 0.72 to 0.94
```

With only 50 test images, "84%" could easily be 72% or 94%. This method, resampling your own data, is the **bootstrap**. If images come in groups, resample the groups.

## Look at the mistakes

Numbers tell you **how many** errors there are. Only looking tells you **why**. Open every wrong image. You may find blur, shadows, or wrong labels.

> **Coming from R?** `yardstick` has the same measures.

## Common mistakes

- Reporting only accuracy.
- Choosing the threshold on the test set.
- Celebrating 2% better on 50 images.

## Practical applications

Telling your supervisor not just "84%", but which panicles the model gets wrong.

## Exercises

**Level 1**

1. A model finds 8 of 10 diseased plants and raises 2 false alarms. What are its precision and recall?
2. Which matters more when screening for a disease that spreads fast?

**Level 2**

3. Two classes have 900 and 100 examples. What are the accuracy and balanced accuracy of always guessing the larger one?
4. Compare your own scoring of 20 photos on two different days with kappa.

## Challenge

5. A missed diseased field costs 1,000, and a false alarm costs 50. With the `truth` and `chance` arrays above, find the threshold with the lowest total cost.

## Summary

Look at the confusion matrix. Choose precision, recall or F1 by the cost of mistakes. Report uncertainty, and study the errors.

## Further reading

- [scikit-learn: Metrics and scoring](https://scikit-learn.org/stable/modules/model_evaluation.html)

[← Previous](02-preparing-data.md) | [Stage overview](../README.md) | [Next: Improving models →](04-improving-models.md)

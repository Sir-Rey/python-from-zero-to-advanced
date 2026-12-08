# Lesson 4: Matplotlib

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/04-matplotlib.ipynb)

## Learning objectives

- Draw line, scatter and bar charts, and histograms.
- Label a chart properly.
- Save a figure for a report.

## At a glance

| | |
|---|---|
| **What it is** | Python's main plotting library |
| **Why it exists** | To give you full control over every part of a figure |
| **Install** | `python -m pip install matplotlib` |
| **Import** | `import matplotlib.pyplot as plt` |
| **Main objects** | `Figure` (the page) and `Axes` (one chart on it) |
| **Limits** | Complex statistical charts take many lines. Seaborn helps |
| **Use it when** | You need a figure for a report or thesis |

## The idea in plain English

The **Figure** is a sheet of paper. An **Axes** is one chart drawn on it. You get both, draw on the axes, add labels, then show or save the sheet.

## Why it matters

A good chart shows in a second what a table hides.

## The pattern

```python
import matplotlib.pyplot as plt

days = [0, 10, 20, 30, 40]
heights_cm = [2, 8, 25, 60, 95]

fig, ax = plt.subplots()
ax.plot(days, heights_cm, marker="o")
ax.set_xlabel("Days after sowing")
ax.set_ylabel("Height (cm)")
ax.set_title("Sorghum growth")
plt.show()
```

**Line by line:** `plt.subplots()` makes a figure and an axes. `ax.plot` draws a line, with a dot at each point. Then come the labels, **with units**. `plt.show()` displays it. Every example below follows this pattern.

### Scatter plot

```python
import matplotlib.pyplot as plt
import numpy as np

rng = np.random.default_rng(1)
damage = rng.uniform(0, 45, 30)
grain = 4.4 - 0.045 * damage + rng.normal(0, 0.2, 30)

fig, ax = plt.subplots()
ax.scatter(damage, grain, alpha=0.7)
ax.set_xlabel("Bird damage (%)")
ax.set_ylabel("Yield (t/ha)")
plt.show()
```

`alpha` makes the dots see-through, so you can see where they overlap. Use a scatter plot for the relationship between two measurements.

### Bar chart with error bars

```python
import matplotlib.pyplot as plt

varieties = ["A", "B", "C"]
means = [3.5, 3.6, 3.6]
errors = [0.2, 0.1, 0.4]

fig, ax = plt.subplots()
ax.bar(varieties, means, yerr=errors, capsize=5, color="tab:green")
ax.set_xlabel("Variety")
ax.set_ylabel("Mean yield (t/ha)")
ax.set_ylim(bottom=0)
plt.show()
```

Bars must start at zero. Say in the caption what the error bars show: standard deviation, standard error or a confidence interval.

### Histogram

```python
import matplotlib.pyplot as plt
import numpy as np

heights = np.random.default_rng(2).normal(150, 12, 200)

fig, ax = plt.subplots()
ax.hist(heights, bins=15, edgecolor="white")
ax.axvline(heights.mean(), color="black", linestyle="--", label="mean")
ax.set_xlabel("Height (cm)")
ax.set_ylabel("Number of plants")
ax.legend()
plt.show()
```

A histogram shows how values are spread out. `axvline` draws a vertical line.

## More examples

### Several lines and a legend

```python
import matplotlib.pyplot as plt

weeks = [1, 2, 3, 4]
fig, ax = plt.subplots()
ax.plot(weeks, [5, 12, 30, 48], marker="o", label="no net")
ax.plot(weeks, [1, 2, 4, 5], marker="s", linestyle="--", label="net")
ax.set_xlabel("Week after flowering")
ax.set_ylabel("Bird damage (%)")
ax.legend(title="Protection")
plt.show()
```

Different markers and line styles help people who can't tell the colours apart, and they survive black-and-white printing.

### Two charts side by side

```python
import matplotlib.pyplot as plt

fig, (left, right) = plt.subplots(1, 2, figsize=(8, 3), sharey=True)
left.bar(["A", "B", "C"], [2.9, 3.4, 2.6])
left.set_title("No net")
left.set_ylabel("Yield (t/ha)")
right.bar(["A", "B", "C"], [4.2, 4.0, 4.6])
right.set_title("Net")
fig.tight_layout()
plt.show()
```

`sharey=True` gives both charts the same scale, so the comparison is fair. `tight_layout` prevents overlapping labels.

### From a DataFrame

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import matplotlib.pyplot as plt
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
fig, ax = plt.subplots()
for protection, group in trial.groupby("protection"):
    ax.scatter(group["bird_damage_pct"], group["yield_t_ha"], label=protection)
ax.set_xlabel("Bird damage (%)")
ax.set_ylabel("Yield (t/ha)")
ax.legend()
print(len(ax.collections), "groups drawn")
plt.show()
```

Output:

```text
2 groups drawn
```

Looping over a `groupby` gives each group's name and rows.

### Show an image

```python
import matplotlib.pyplot as plt
import numpy as np

image = np.zeros((60, 90, 3), dtype=np.uint8)
image[:, :30] = [34, 139, 34]
image[:, 30:60] = [139, 69, 19]
image[:, 60:] = [255, 215, 0]

fig, ax = plt.subplots()
ax.imshow(image)
ax.axis("off")
plt.show()
```

Each pixel has three numbers: red, green and blue.

### A note on the chart

```python
import matplotlib.pyplot as plt

fig, ax = plt.subplots()
ax.plot([1, 2, 3, 4], [20, 22, 38, 23], marker="o")
ax.annotate("heat wave", xy=(3, 38), xytext=(1.4, 35), arrowprops={"arrowstyle": "->"})
ax.set_xlabel("Week")
ax.set_ylabel("Temperature (C)")
plt.show()
```

### Save it

```python
from pathlib import Path

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(5, 3))
ax.plot([1, 2, 3])
fig.savefig("figure_1.png", dpi=300, bbox_inches="tight")
fig.savefig("figure_1.pdf")
plt.close(fig)
print(Path("figure_1.png").exists(), Path("figure_1.pdf").exists())
```

Output:

```text
True True
```

Use at least 300 dpi for print. PDF and SVG stay sharp at any size. Save **before** `plt.show()`, because some systems clear the figure afterwards.

## Which chart?

| Question | Chart |
|---|---|
| How does it change over time? | Line |
| Are two measurements related? | Scatter |
| How do groups compare? | Box plot, or dots (bars for totals and counts) |
| How are values spread out? | Histogram |

> **Coming from R?** The style is closer to base R than to ggplot2: you draw one piece after another. The `plotnine` library copies ggplot2, if you miss it.

## Common mistakes

- No units on the axes.
- Bars that don't start at zero.
- Red and green as the only difference between groups.
- Too much in one chart. Two simple charts are better.

## Practical applications

Every figure in your thesis.

## Exercises

**Level 1**

1. What is the difference between a figure and an axes?
2. Which chart shows how 500 plant heights are spread out?

**Level 2**

3. Plot the rainfall `[0, 12, 5, 0, 30, 8, 0]` as bars, with days 1 to 7 and proper labels.
4. Make a box plot of yield for the two kinds of protection with `ax.boxplot`. Remove missing values first with `.dropna()`.

## Challenge

5. Make a figure with three charts, one for each variety, showing yield with and without nets. Use the same y-axis for all, and save it at 300 dpi.

## Summary

Get `fig, ax`, draw, label with units, and save. Choose the chart that answers your question.

## Further reading

- [Matplotlib: Quick start guide](https://matplotlib.org/stable/users/explain/quick_start.html)
- [Matplotlib gallery](https://matplotlib.org/stable/gallery/)

[← Previous](03-pandas.md) | [Stage overview](../README.md) | [Next: Seaborn →](05-seaborn.md)

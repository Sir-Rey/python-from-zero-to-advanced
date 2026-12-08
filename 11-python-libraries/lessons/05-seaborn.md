# Lesson 5: Seaborn

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/05-seaborn.ipynb)

## Learning objectives

- Draw statistical charts from a DataFrame.
- Show groups with colour and panels.
- Choose honest charts for small samples.

## At a glance

| | |
|---|---|
| **What it is** | Statistical charts built on Matplotlib |
| **Why it exists** | Grouped charts need a lot of Matplotlib code |
| **Install** | `python -m pip install seaborn` |
| **Import** | `import seaborn as sns` |
| **Main idea** | Give it a tidy DataFrame and name the columns |
| **Limits** | For unusual designs, go back to Matplotlib |
| **Use it when** | You compare groups or explore data |

## The idea in plain English

With Matplotlib, you draw each mark. With Seaborn, you **describe** the chart: "yield on the y-axis, variety on the x-axis, colour by protection". It works out the rest.

It needs **tidy** data: one row per observation, and one column per variable.

## Why it matters

You can look at your data in ten different ways within a few minutes.

## Get the data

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
print(trial.shape)
```

Output:

```text
(24, 7)
```

`set_theme` gives all later charts a clean style, with colours that colour-blind readers can tell apart.

## Simple examples

### Scatter with colour and shape

```python continue
ax = sns.scatterplot(data=trial, x="bird_damage_pct", y="yield_t_ha", hue="variety", style="protection")
ax.set(xlabel="Bird damage (%)", ylabel="Yield (t/ha)")
plt.show()
```

`hue` sets the colour and `style` the marker. Four variables in one line of code. Seaborn returns a Matplotlib axes, so everything from the last lesson still works.

### Box plot with the real points

```python continue
ax = sns.boxplot(data=trial, x="variety", y="yield_t_ha", hue="protection", fill=False)
sns.stripplot(data=trial, x="variety", y="yield_t_ha", hue="protection", dodge=True, legend=False, ax=ax)
ax.set(xlabel="Variety", ylabel="Yield (t/ha)")
plt.show()
```

The box holds the middle half of the values, and its line is the median. With only four plots per group, always show the **individual points** too.

### Means with confidence intervals

```python continue
ax = sns.pointplot(data=trial, x="variety", y="yield_t_ha", hue="protection", errorbar=("ci", 95), seed=1)
ax.set(xlabel="Variety", ylabel="Mean yield (t/ha)")
plt.show()
```

Lines that aren't parallel suggest an **interaction**: here, nets help variety C more than variety B.

## More examples

### Distribution

```python continue
ax = sns.histplot(data=trial, x="height_cm", hue="variety", bins=12)
ax.set(xlabel="Height (cm)", ylabel="Plots")
plt.show()
```

### A fitted line

```python continue
ax = sns.regplot(data=trial, x="bird_damage_pct", y="yield_t_ha", seed=1)
ax.set(xlabel="Bird damage (%)", ylabel="Yield (t/ha)")
plt.show()
```

The shaded band shows how uncertain the line is. A line on a chart is not proof of cause.

### A panel for each group

```python continue
grid = sns.catplot(
    data=trial, x="protection", y="yield_t_ha", col="variety", kind="strip", height=3, aspect=0.8
)
grid.set_axis_labels("Protection", "Yield (t/ha)")
print(grid.axes.size, "panels")
plt.show()
```

Output:

```text
3 panels
```

`col="variety"` makes one panel per variety, all with the same scale.

### Correlation heatmap

```python continue
correlation = trial[["height_cm", "bird_damage_pct", "yield_t_ha"]].corr()
ax = sns.heatmap(correlation, annot=True, fmt=".2f", cmap="vlag", vmin=-1, vmax=1)
print(correlation.round(2))
plt.show()
```

Output:

```text
                 height_cm  bird_damage_pct  yield_t_ha
height_cm             1.00            -0.37        0.04
bird_damage_pct      -0.37             1.00       -0.94
yield_t_ha            0.04            -0.94        1.00
```

`vmin=-1, vmax=1` makes the colours comparable between charts.

### Everything against everything

```python continue
grid = sns.pairplot(trial, vars=["height_cm", "bird_damage_pct", "yield_t_ha"], hue="protection", height=2)
print(grid.axes.shape)
plt.show()
```

Output:

```text
(3, 3)
```

### From wide to tidy

```python
import pandas as pd

wide = pd.DataFrame({"variety": ["A", "B"], "net": [4.2, 4.0], "none": [2.9, 3.4]})
tidy = wide.melt(id_vars="variety", var_name="protection", value_name="yield_t_ha")
print(tidy)
```

Output:

```text
  variety protection  yield_t_ha
0       A        net         4.2
1       B        net         4.0
2       A       none         2.9
3       B       none         3.4
```

`melt` turns a wide table, such as you might find in a paper, into the tidy form that Seaborn needs.

## Honest charts

| Number of values in each group | Show |
|---|---|
| Fewer than 10 | Every point |
| 10 to 50 | Box plot and points |
| More | Box plot, violin plot or histogram |

> **Coming from R?** This is the closest common match to ggplot2: `aes(x, y, colour)` becomes `x=, y=, hue=`, and `facet_wrap` becomes `col=`.

## Common mistakes

- Giving it wide data.
- Bar charts that hide the spread of a small sample.
- Not saying what the error bars mean.

## Practical applications

Exploring field trials before you run any statistical test.

## Exercises

**Level 1**

1. What does `hue` do?
2. What is tidy data?

**Level 2**

3. Draw a box plot of bird damage by protection, with the points on top.
4. Draw a scatter plot of height against bird damage, coloured by variety. What do you notice?

## Challenge

5. Choose one message from the trial, such as "nets protect yield, most of all in variety C". Make the best single chart for it, with a title that states the message.

## Summary

Describe the chart by naming columns. Show individual points for small samples.

## Further reading

- [Seaborn: An introduction](https://seaborn.pydata.org/tutorial/introduction.html)

[← Previous](04-matplotlib.md) | [Stage overview](../README.md) | [Next: SciPy →](06-scipy.md)

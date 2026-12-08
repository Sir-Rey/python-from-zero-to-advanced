# Project 11: Data visualisation report

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/11-visualisation-report.ipynb)

## Problem statement

A farmers' group asks: "Are nets worth it, and for which variety?" Answer with **one figure** that can be understood in 30 seconds, and a short text. Use the course's simulated trial.

## Learning objectives

- Choose charts that answer a question.
- Design for readers who aren't scientists.
- Write chart code that can be tested.

## Required concepts

pandas, Matplotlib and Seaborn (Stage 11), grouping and honest summaries (Stage 12).

## Requirements

1. `prepare(path)` loads the data and drops plots without a yield.
2. `gains(data)` returns a Series with the extra yield from nets for each variety, largest first.
3. `draw_report(data)` returns a Matplotlib figure with two panels:
   - **left:** every plot's yield, with and without nets, for each variety
   - **right:** the extra yield from nets for each variety, as bars that start at zero
4. Both panels have axis labels with units, and the figure has a title that states the main message.
5. The colours work for colour-blind readers and in black and white.
6. Save the figure as a PNG at 300 dpi, and write a caption and three sentences for farmers.

## Step-by-step guidance

1. Sketch the figure on paper first.
2. Write `gains` with `pivot_table`, and check it against Stage 12.
3. Draw each panel separately, then combine them with `plt.subplots(1, 2)`.
4. Use different markers as well as colours.
5. Show it to someone for 30 seconds, and ask what it says. Improve it.

Get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

## Expected output

`gains` should give:

```text
variety
C    1.92
A    1.23
B    0.65
```

Your figure will look different from others', and that's fine.

## Your program

```python exercise
import matplotlib.pyplot as plt
import pandas as pd


def prepare(path):
    """Load the trial and drop plots without a yield."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
data = prepare("sorghum_trial.csv")
assert len(data) == 23
for variety, expected in {"C": 1.925, "A": 1.225, "B": 0.65}.items():
    assert abs(gains(data)[variety] - expected) < 0.001
assert list(gains(data).index) == ["C", "A", "B"]
fig = draw_report(data)
left, right = fig.axes[:2]
assert "t/ha" in left.get_ylabel()
assert "t/ha" in right.get_ylabel()
assert right.get_ylim()[0] == 0
assert len(right.patches) == 3
assert fig.get_suptitle() != ""
print("All tests passed")
```

Tests can't judge whether a chart is clear. Only people can.

## Extension challenges

- Add money: if sorghum sells at 400 per tonne and nets cost 300 per hectare each season, which varieties pay off? (These prices are invented.)
- Make a version without any text smaller than 14 points, for a poster.
- Translate the labels into a local language.

[← Previous project](10-dataset-explorer.md) | [All projects](../README.md)

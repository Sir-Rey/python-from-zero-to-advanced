# Project 10: Agricultural dataset explorer

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/10-dataset-explorer.ipynb)

## Problem statement

Birds can destroy a large part of a sorghum harvest. Using the course's simulated trial, explore how bird damage, nets and variety relate to yield. Your program should let a user filter, group and summarise the data.

## Learning objectives

- Design a class that answers questions about data.
- Chain small operations together.
- Describe results honestly.

## Required concepts

Everything from Stages 05 to 07.

## Requirements

1. `TrialData.from_csv(path)` loads the file. Empty measurements become `None`.
2. `len(trial)` gives the number of rows.
3. `trial.where(column, value)` returns a **new** `TrialData` that contains only the matching rows.
4. `trial.mean(column)` ignores missing values, and returns `None` if there are no values.
5. `trial.group_mean(group_column, value_column)` returns a dictionary.
6. An unknown column raises a `ValueError` that lists the columns that exist.
7. A report compares damage and yield with and without nets, for each variety.

## Step-by-step guidance

1. Load the data and check that `len(trial)` is 24.
2. Write `where`. Because it returns a `TrialData`, you can chain: `trial.where("variety", "A").where("protection", "net")`.
3. Build `group_mean` from `where` and `mean`.
4. Write the report with a nested loop.

Get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

## Expected output

```text
Variety  Protection  Damage %  Yield t/ha
A        none            31.2        2.92
A        net              4.5        4.15
B        none            18.3        3.35
B        net              3.0        4.00
C        none            40.5        2.62
C        net              6.5        4.55
```

## Your program

```python exercise
import csv

MEASUREMENTS = ["height_cm", "bird_damage_pct", "yield_t_ha"]


class TrialData:
    """Rows from a field trial, with tools to explore them."""

    def __init__(self, rows):
        self.rows = rows
```

## Testing

```python exercise
import math

trial = TrialData.from_csv("sorghum_trial.csv")
assert len(trial) == 24
assert len(trial.where("protection", "net")) == 12
assert len(trial.where("variety", "A").where("protection", "net")) == 4
assert len(trial) == 24
assert math.isclose(trial.where("variety", "C").where("protection", "net").mean("yield_t_ha"), 4.55)
assert trial.where("variety", "Z").mean("yield_t_ha") is None
assert set(trial.group_mean("variety", "height_cm")) == {"A", "B", "C"}
try:
    trial.mean("yeild")
    print("Should have failed")
except ValueError as error:
    assert "yield_t_ha" in str(error)
    print("All tests passed")
```

## Questions to answer

Write a sentence or two for each:

1. Which variety suffers most from birds without nets?
2. Which variety gains the most yield from nets?
3. Why might the tallest variety have less damage? Can this trial prove it?
4. Which plots had missing values, and could that change your conclusions?

## Extension challenges

- Add `trial.where_above(column, limit)`.
- Calculate the correlation between bird damage and yield, using your function from Project 6.
- Load a dataset from your own work. Which parts of your class can you use unchanged?

**Finished all five?** You can now design complete programs. [Project 11](11-visualisation-report.md) opens after Stage 12. Continue to [Stage 08](../../08-advanced-python/README.md).

[← Previous project](09-file-organiser.md) | [All projects](../README.md) | [Next project →](11-visualisation-report.md)

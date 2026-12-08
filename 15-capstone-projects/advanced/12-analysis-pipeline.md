# Project 12: Scientific data analysis pipeline

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/12-analysis-pipeline.ipynb)

## Problem statement

A research group collects plant heights every week in separate CSV files, typed by different people. Build a pipeline that turns the whole folder into checked data, a database, growth rates and a report, with **one command**.

## Learning objectives

- Combine files, cleaning, a database and reporting.
- Design for bad input.
- Make the work repeatable.

## Required concepts

Stages 05, 06, 10, 12 and 13.

## Requirements

1. `load_folder(folder)` reads every `week_*.csv` and returns the valid rows and a list of problems. Columns: `plot`, `variety`, `height_cm`. The week number comes from the file name.
2. Standardise the text. Refuse heights that aren't numbers from 1 to 400, and a plot that appears twice in the same week.
3. `store(data, db)` saves to SQLite. Running it twice must not create duplicates.
4. `growth(db)` returns the mean growth in cm per week for each variety, from each plot's first and last week.
5. `run(folder, target)` does it all. It writes `growth.csv` and `problems.txt`, and returns the growth table.

## Step-by-step guidance

1. Create the practice files below, and work out one variety's growth by hand.
2. Collect problems as sentences: file, row and reason.
3. Use a primary key of (plot, week), and an upsert.
4. Write a test for each kind of bad input.
5. Put it in a project folder with a README, tests and GitHub Actions (Stage 10).

```python exercise
from pathlib import Path

Path("weeks").mkdir(exist_ok=True)
files = {
    "week_1.csv": "plot,variety,height_cm\n1,A,10\n2,B,12\n3,a ,11\n",
    "week_2.csv": "plot,variety,height_cm\n1,A,25\n2,B,tall\n3,A,27\n3,A,27\n",
    "week_3.csv": "plot,variety,height_cm\n1,A,40\n2,B,52\n3,A,4100\n",
}
for name, text in files.items():
    Path("weeks", name).write_text(text, encoding="utf-8")
```

## Expected output

```text
variety  cm_per_week
      A         15.5
      B         20.0
3 problems
```

Variety A: plot 1 grew 30 cm in 2 weeks (15.0), and plot 3 grew 16 cm in 1 week (16.0).

## Your program

```python exercise
import sqlite3
from pathlib import Path

import pandas as pd


def load_folder(folder):
    """Return the valid rows and a list of problems."""
    # Replace this line with your code
    return None, []
```

## Testing

```python exercise
table = run("weeks", "output")
assert table.set_index("variety")["cm_per_week"].round(2).to_dict() == {"A": 15.5, "B": 20.0}
problems = Path("output/problems.txt").read_text(encoding="utf-8").splitlines()
assert len(problems) == 3
assert all("week_" in problem for problem in problems)
again = run("weeks", "output")
assert again.equals(table)
data, _ = load_folder("weeks")
assert set(data["variety"]) == {"A", "B"}
assert len(data) == 7
print("All tests passed")
```

## Extension challenges

- Add a chart of each plot over time to the report.
- Warn when a plant has "shrunk" by more than 5 cm.
- Run it every night with a scheduler.

[All projects](../README.md) | [Next project →](13-image-application.md)

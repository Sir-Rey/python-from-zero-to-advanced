# Project 5: Data summary program

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/05-data-summary.ipynb)

## Problem statement

You receive plant heights from a field trial. Some values are missing or impossible. Build a program that cleans the data, summarises it for each variety and draws a simple chart from text.

## Learning objectives

- Follow a data workflow: clean, group, summarise, report.
- Break a larger problem into small, tested functions.

## Required concepts

Everything from Stages 01 to 04.

## Requirements

1. `clean(records)` returns only the records with a height from 1 to 400 cm, and leaves the original list unchanged.
2. `group_heights(records)` returns a dictionary with a list of heights for each variety.
3. `summarise(values)` returns a dictionary with `count`, `mean`, `min`, `max` and `sd` (the sample standard deviation). With fewer than 2 values, `sd` is `None`.
4. The report shows how many records were removed, then one line for each variety, from tallest to shortest mean, with one `#` for every 10 cm of the mean.

## Step-by-step guidance

1. Start with `clean`. A comprehension works well.
2. Write `group_heights`, using the grouping pattern from Stage 03.
3. Write `summarise`. Use the `statistics` module.
4. Print the report without the chart. Then add `"#" * int(mean / 10)`.

## Expected output

```text
Removed 2 of 9 records
Variety  n   Mean     SD
B        2  180.0   14.1  ##################
A        3  150.0   10.0  ###############
C        2  121.0    1.4  ############
```

## Your program

The data is simulated. The value -99 means "missing", and 1500 is a typing mistake.

```python exercise
records = [
    ("A", 140), ("B", 170), ("C", 120),
    ("A", 150), ("B", -99), ("C", 122),
    ("A", 160), ("B", 190), ("C", 1500),
]


def clean(records):
    """Return only the records with a possible height."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
assert clean([("A", 140), ("B", -99), ("C", 1500)]) == [("A", 140)]
assert clean([]) == []
assert group_heights([("A", 1), ("B", 2), ("A", 3)]) == {"A": [1, 3], "B": [2]}
assert summarise([140, 150, 160])["mean"] == 150
assert summarise([140, 150, 160])["sd"] == 10
assert summarise([140])["sd"] is None
print("All tests passed")
```

## Extension challenges

- List the removed records with a reason for each. Researchers must be able to explain what they left out.
- Add the median, and the coefficient of variation (the SD as a percentage of the mean).
- Use data from your own field, lab or daily life.

**Finished all five?** You can now write real programs. Check the [roadmap](../../README.md#learning-roadmap) for the next stage.

[← Previous project](04-grade-calculator.md) | [All projects](../README.md)

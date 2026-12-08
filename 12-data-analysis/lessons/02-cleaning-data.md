# Lesson 2: Cleaning data

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/12-data-analysis/02-cleaning-data.ipynb)

## Learning objectives

- Repair column names, text, numbers and dates.
- Remove duplicates and handle impossible values.
- Keep a record of every change.

## Introduction

Real data is untidy. Cleaning often takes longer than the analysis itself, and it decides whether the analysis can be trusted.

## The idea in plain English

Think of washing vegetables. You remove the dirt, throw away what's rotten, and don't pretend that a stone is a potato. You also never wash the only sample you have: the raw file stays untouched.

## Why it matters

Every cleaning choice can change the result, so it must be visible in your code.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/field_messy.csv"
urlretrieve(url, "field_messy.csv")
```

```python
import pandas as pd

raw = pd.read_csv("field_messy.csv")
data = raw.copy()
print(len(data))
```

Output:

```text
10
```

## Step by step

### Column names

```python continue
data.columns = (
    data.columns.str.strip().str.lower().str.replace(" (cm)", "_cm", regex=False).str.replace(" ", "_")
)
print(data.columns.tolist())
```

Output:

```text
['plot', 'variety', 'height_cm', 'sown', 'notes']
```

`.str` applies a string method to every item.

### Text

```python continue
print(sorted(data["variety"].unique().tolist()))
data["variety"] = data["variety"].str.strip().str.upper()
print(sorted(data["variety"].unique().tolist()))
```

Output:

```text
[' c', 'A', 'B', 'C', 'a ']
['A', 'B', 'C']
```

Five "varieties" become the real three.

### Numbers stored as text

```python continue
text = data["height_cm"].astype("string").str.replace("cm", "", regex=False).str.strip()
data["height_cm"] = pd.to_numeric(text, errors="coerce")
print(data["height_cm"].tolist())
```

Output:

```text
[148, 151, 172, <NA>, 135, 135, 1380, <NA>, 169, -99]
```

`172 cm` was rescued.

### Codes for missing

```python continue
data.loc[data["height_cm"] == -99, "height_cm"] = None
print(data["height_cm"].isna().sum(), "missing")
```

Output:

```text
3 missing
```

### Duplicates

```python continue
print(data.duplicated().sum(), "exact copy")
data = data.drop_duplicates()
print(len(data), data["plot"].is_unique)
```

Output:

```text
1 exact copy
9 True
```

Look before you delete. Two plots can honestly have the same height, but not the same plot number.

### Impossible values

```python continue
suspicious = ~data["height_cm"].between(30, 400) & data["height_cm"].notna()
print(data.loc[suspicious, ["plot", "height_cm", "notes"]])
```

Output:

```text
   plot  height_cm         notes
6     6       1380  check height
```

1380 is probably 138.0 with a lost decimal point. But "probably" isn't good enough. Check the field book. If you can't confirm it, treat it as missing:

```python continue
data.loc[suspicious, "height_cm"] = None
print(data["height_cm"].notna().sum(), "usable heights")
```

Output:

```text
5 usable heights
```

`~` means "not".

### Dates

```python continue
data["sown"] = pd.to_datetime(data["sown"], format="%Y-%m-%d")
print(data["sown"].dt.day.value_counts().sort_index().to_dict())
```

Output:

```text
{14: 4, 15: 5}
```

### Check the result

```python continue
assert data["plot"].is_unique
assert set(data["variety"]) == {"A", "B", "C"}
assert data["height_cm"].dropna().between(30, 400).all()
print("All checks passed")
```

Output:

```text
All checks passed
```

## More examples

### Correct known spelling mistakes

```python
import pandas as pd

protection = pd.Series(["net", "Net ", "nett", "none", "no net"])
corrections = {"nett": "net", "no net": "none"}
clean = protection.str.strip().str.lower().replace(corrections)
print(clean.tolist())
```

Output:

```text
['net', 'net', 'net', 'none', 'none']
```

A dictionary of corrections documents exactly what you changed.

### Values you didn't expect

```python continue
allowed = {"net", "none"}
unknown = set(pd.Series(["net", "guard"])) - allowed
print(unknown)
```

Output:

```text
{'guard'}
```

### Split a column

```python
import pandas as pd

samples = pd.DataFrame({"code": ["GH-2026-A", "GH-2026-B"]})
samples[["country", "year", "variety"]] = samples["code"].str.split("-", expand=True)
print(samples["variety"].tolist(), samples["year"].astype(int).tolist())
```

Output:

```text
['A', 'B'] [2026, 2026]
```

### Take a number out of text

```python
import pandas as pd

notes = pd.Series(["plot 3 flooded", "plot 12 ok", "no plot"])
print(notes.str.extract(r"plot (\d+)")[0].astype("Float64").tolist())
```

Output:

```text
[3.0, 12.0, <NA>]
```

`extract` uses the regular expressions from Stage 08. `<NA>` is pandas' other way to write "missing".

### Order categories properly

```python
import pandas as pd

severity = pd.Series(["low", "high", "medium", "low"])
levels = pd.CategoricalDtype(["low", "medium", "high"], ordered=True)
severity = severity.astype(levels)
print(severity.sort_values().tolist())
print((severity >= "medium").sum())
```

Output:

```text
['low', 'low', 'medium', 'high']
2
```

In alphabetical order, "high" would come before "low".

### Keep a cleaning log

```python
import pandas as pd

log = []


def drop_rows(data, mask, reason):
    """Remove rows and record why."""
    log.append({"reason": reason, "rows": int(mask.sum())})
    return data[~mask]


data = pd.DataFrame({"plot": [1, 1, 2, 3], "height": [150, 150, 999, 160]})
data = drop_rows(data, data.duplicated(), "exact duplicate")
data = drop_rows(data, data["height"] > 400, "height above 400 cm")
print(len(data))
print(pd.DataFrame(log))
```

Output:

```text
2
                reason  rows
0      exact duplicate     1
1  height above 400 cm     1
```

You can copy this table straight into your methods section.

### All in one function

```python
import pandas as pd


def clean_field_data(path):
    """Load and clean a field file. The raw file isn't changed."""
    data = pd.read_csv(path)
    data.columns = ["plot", "variety", "height_cm", "sown", "notes"]
    height = data["height_cm"].astype("string").str.replace("cm", "").str.strip()
    data = data.assign(
        variety=data["variety"].str.strip().str.upper(),
        height_cm=pd.to_numeric(height, errors="coerce"),
        sown=pd.to_datetime(data["sown"]),
    ).drop_duplicates()
    data["height_cm"] = data["height_cm"].where(data["height_cm"].between(30, 400))
    return data.reset_index(drop=True)


clean = clean_field_data("field_messy.csv")
print(clean.shape, clean["height_cm"].tolist())
```

Output:

```text
(9, 5) [148, 151, 172, <NA>, 135, <NA>, <NA>, 169, <NA>]
```

`.where(condition)` keeps values where the condition is true, and makes the rest missing. Next year's file can be cleaned with one line.

> **Coming from R?** `.str` methods are like `stringr`, and `assign` is like `mutate()`.

## Common mistakes

- Changing the raw file.
- Guessing corrections.
- Removing a value **because** it spoils your result. Decide the rules before you look at the outcome.

## Practical applications

Any file typed by hand, especially by several people.

## Exercises

**Level 1**

1. Why work on a copy?
2. What's wrong with replacing 1380 by 138 without checking?

**Level 2**

3. Clean `pd.Series([" 12.5 kg", "13kg", "n/a", "14,2"])` into numbers.
4. Count how many rows of `field_messy.csv` each cleaning step affects.

## Challenge

5. Write `validate(data)`, which returns a list of problems in plain English. Run it on the messy and the cleaned data.

## Summary

Names, text, numbers, codes, duplicates, impossible values, dates, checks. Log everything, and keep the raw file.

## Further reading

- [pandas: Working with text data](https://pandas.pydata.org/docs/user_guide/text.html)

[← Previous](01-importing-and-inspecting.md) | [Stage overview](../README.md) | [Next: Missing values →](03-missing-values.md)

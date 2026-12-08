# Lesson 5: Defensive, reliable code

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/06-error-handling/05-defensive-code.ipynb)

## Learning objectives

- Check data before using it.
- Keep bad records separate, with a reason.
- Write functions that fail early and clearly.

## Introduction

Defensive driving means expecting others to make mistakes. **Defensive programming** means expecting missing values, typing errors and odd files, and deciding in advance what should happen.

## The idea in plain English

Put a guard at the door. Check each thing as it enters, let the good ones through, and write down why you turned others away. Inside, everyone can relax.

## Why it matters

A wrong result that looks right is the worst kind. Checks at the start protect everything that follows.

## Simple examples

### Guard clauses

```python
def yield_t_per_ha(grain_kg, area_m2):
    """Return the yield in tonnes per hectare."""
    if grain_kg < 0:
        raise ValueError("grain_kg cannot be negative")
    if area_m2 <= 0:
        raise ValueError("area_m2 must be above 0")
    return (grain_kg / 1000) / (area_m2 / 10_000)


print(round(yield_t_per_ha(6.3, 15), 2))
```

Output:

```text
4.2
```

The checks come first. After them, the calculation can trust its input.

### Standardise text

```python
raw_values = ["Net", " net", "NET ", "nett", "none"]
allowed = {"net", "none"}

for raw in raw_values:
    value = raw.strip().lower()
    if value in allowed:
        print(f"{raw!r} -> {value!r}")
    else:
        print(f"{raw!r} -> not recognised")
```

Output:

```text
'Net' -> 'net'
' net' -> 'net'
'NET ' -> 'net'
'nett' -> not recognised
'none' -> 'none'
```

Three spellings are repaired safely. `nett` is probably a typing mistake, but the program reports it and doesn't guess.

## More examples: check a whole dataset

### A function that lists the problems

```python
def find_problems(row):
    """Return a list of problems in one record."""
    problems = []
    if row.get("variety") not in {"A", "B", "C"}:
        problems.append(f"unknown variety {row.get('variety')!r}")
    try:
        height = float(row.get("height_cm", ""))
    except ValueError:
        problems.append("height is not a number")
    else:
        if not 1 <= height <= 400:
            problems.append(f"height {height} is out of range")
    return problems


print(find_problems({"variety": "A", "height_cm": "150"}))
print(find_problems({"variety": "Z", "height_cm": "tall"}))
```

Output:

```text
[]
["unknown variety 'Z'", 'height is not a number']
```

It returns **all** the problems, so the person fixing the data sees everything at once.

### Separate good and bad records

```python continue
rows = [
    {"plot": 1, "variety": "A", "height_cm": "150"},
    {"plot": 2, "variety": "D", "height_cm": "160"},
    {"plot": 3, "variety": "B", "height_cm": "1700"},
    {"plot": 4, "variety": "C"},
    {"plot": 5, "variety": "C", "height_cm": "135"},
]

good = []
bad = []
for row in rows:
    problems = find_problems(row)
    if problems:
        bad.append((row["plot"], problems))
    else:
        good.append(row)

print(f"{len(good)} good, {len(bad)} bad")
for plot, problems in bad:
    print(f"Plot {plot}: {'; '.join(problems)}")
```

Output:

```text
2 good, 3 bad
Plot 2: unknown variety 'D'
Plot 3: height 1700.0 is out of range
Plot 4: height is not a number
```

An empty list counts as false, so `if problems` means "if there are any".

### Stop if too much is wrong

```python continue
share_bad = len(bad) / len(rows)
if share_bad > 0.2:
    print(f"Warning: {share_bad:.0%} of records have problems. Check the source.")
```

Output:

```text
Warning: 60% of records have problems. Check the source.
```

One bad record is normal. More than half suggests that something larger is wrong, such as a shifted column.

### Check the columns first

```python error
def check_columns(row, required):
    """Raise an error if a column is missing."""
    missing = sorted(set(required) - set(row))
    if missing:
        raise ValueError(f"missing columns: {', '.join(missing)}")


check_columns({"plot": 1, "height_cm": 150}, ["plot", "height_cm"])
print("First file is fine")
check_columns({"plot": 1, "Height": 150}, ["plot", "height_cm", "variety"])
```

Output:

```text
First file is fine
ValueError: missing columns: height_cm, variety
```

### Don't lose existing results

```python
from pathlib import Path


def save_new(path, text):
    """Save text, but never replace an existing file."""
    if path.exists():
        raise FileExistsError(f"{path.name} already exists")
    path.write_text(text, encoding="utf-8")


path = Path("results.txt")
for attempt in [1, 2]:
    try:
        save_new(path, "mean 4.2")
        print("Saved")
    except FileExistsError as error:
        print("Not saved:", error)
```

Output:

```text
Saved
Not saved: results.txt already exists
```

### Test the awkward cases

```python
def median(values):
    """Return the median of a list of numbers."""
    if not values:
        raise ValueError("median needs at least one value")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


assert median([3, 1, 2]) == 2
assert median([4, 1, 2, 3]) == 2.5
assert median([7]) == 7
assert median([-5, -1]) == -3
try:
    median([])
    print("Should have failed")
except ValueError:
    print("All tests passed")
```

Output:

```text
All tests passed
```

Awkward cases, called **edge cases**, include an empty list, one item, an even count and negative numbers. Bugs love them.

> **Coming from R?** Guard clauses do the job of `stopifnot()`.

## Common mistakes

- **Fixing data silently.** Changing 1700 to 170 is a guess. Report it, and check the field notes.
- **Checking the same thing everywhere.** Check once, when the data enters.
- **Treating missing as zero.** A plot with no measurement did not yield 0.

## Practical applications

Checking field data on the day it's collected, while you can still go back and measure again.

## Exercises

**Level 1**

1. Why is it better to return all problems than to stop at the first?
2. List three edge cases for a function that takes a list.

**Level 2**

3. Write `clean_site(text)`, which accepts "north" or "south" in any capitals with extra spaces, and raises a `ValueError` for anything else.
4. Write `check_damage(value)`, which returns `"ok"`, `"missing"` (for an empty string), `"not a number"` or `"out of range"` (below 0 or above 100).

## Challenge

5. Download `sorghum_trial.csv` as shown in [Stage 05](../../05-file-handling/lessons/04-csv-files.md). Report every plot that has a missing or impossible height, damage or yield.

## Summary

Check data at the door, keep a record of what you turned away, and fail early with clear messages.

## Further reading

- [The Python Tutorial: Errors and Exceptions](https://docs.python.org/3/tutorial/errors.html)

[← Previous](04-debugging.md) | [Stage overview](../README.md) | [Next: Stage 06 assessment →](../assessment.md)

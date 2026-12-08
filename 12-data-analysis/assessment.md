# Stage 12 assessment

Work in a VS Code notebook or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What do you check first in a new dataset?
2. Why is a missing value not a zero?
3. What can go wrong in a join, and how do you prevent it?
4. What is the difference between SD and SE?
5. You score 30 panicles in each of 4 plots per treatment. What is n?
6. How do you know that an analysis is reproducible?

## Debugging

A student wants the mean height of each variety. The code runs, but three decisions are wrong. Find them.

```python exercise
import pandas as pd

data = pd.DataFrame(
    {"plot": [1, 2, 3, 3, 4], "variety": ["A", "a", "B", "B", "B"], "height": [150, 154, -99, -99, 170]}
)
data["height"] = data["height"].replace(-99, 0)
print(data.groupby("variety")["height"].mean())
```

## Mini-project: from messy file to report

**Problem.** A technician sends you this file. Produce a clean table, a summary and a list of what you changed.

```python exercise
from pathlib import Path

Path("seed_test.csv").write_text(
    "Tray,Lot ,Treatment,Planted,Germinated\n"
    "1,X,primed,50,46\n"
    "2,x,Primed ,50,44\n"
    "3,X,control,50,38\n"
    "4,X,control,50,\n"
    "5,Y,primed,50,48\n"
    "6,Y,primed,50,52\n"
    "7,Y,control,50,41\n"
    "7,Y,control,50,41\n"
    "8,Y,CONTROL,50,39\n",
    encoding="utf-8",
)
```

**Requirements**

1. `clean(path)` returns a DataFrame with the columns `tray`, `lot`, `treatment`, `planted`, `germinated` and `percent`, and a list of notes.
2. Trim and standardise the text. Remove the duplicate tray, the tray without a result and the impossible tray.
3. `summarise(data)` returns the number of trays and the mean percentage for each treatment.
4. Test whether priming helps, using total seeds in a chi-squared test.
5. Make one clear chart, and write a two-sentence conclusion.

**Test it**

```python exercise
data, notes = clean("seed_test.csv")
assert list(data.columns) == ["tray", "lot", "treatment", "planted", "germinated", "percent"]
assert len(data) == 6
assert set(data["lot"]) == {"X", "Y"}
assert set(data["treatment"]) == {"primed", "control"}
assert data["percent"].between(0, 100).all()
assert len(notes) == 3
summary = summarise(data).set_index("treatment")
assert summary.loc["primed", "trays"] == 3
assert round(summary.loc["primed", "mean"]) == 92
print("All tests passed")
```

**Think about it.** Seeds in one tray share the same conditions. What does that mean for the chi-squared test?

**Ready to move on?** Do [Project 11](../15-capstone-projects/intermediate/11-visualisation-report.md), then continue to [Stage 13](../13-apis-databases-and-automation/README.md). See the [solutions](../solutions/12-data-analysis.md) when you have tried it.

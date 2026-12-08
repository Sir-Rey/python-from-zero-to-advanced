# Lesson 6: Excel, and a full workflow

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/06-excel-and-workflow.ipynb)

## Learning objectives

- Get data from Excel into Python.
- Bring your own files into Colab or VS Code.
- Run a complete workflow: load, check, clean, summarise, save.

## Introduction

Field data often lives in Excel. This lesson shows how to get it out, then combines everything from this stage in one small pipeline.

## The idea in plain English

A CSV is a plain sheet of paper. An Excel file (`.xlsx`) is a suitcase: several sheets, colours, formulas and charts, packed in a special format. Python's built-in tools can read the paper but can't open the suitcase.

## Why it matters

Moving data between Excel and Python is a daily task for many researchers.

## From Excel to Python

**The simple way.** In Excel, choose **File > Save As** and pick **CSV UTF-8**. Only the sheet you're looking at is saved, so repeat it for each sheet you need.

Two surprises to watch for:

1. Excel puts an invisible mark at the start of such files. Open them with `encoding="utf-8-sig"`, which removes it.
2. In some countries, Excel separates columns with semicolons.

```python
import csv
from pathlib import Path

Path("from_excel.csv").write_text("variety;height\nA;150\nB;171\n", encoding="utf-8-sig")

with open("from_excel.csv", newline="", encoding="utf-8") as file:
    print(list(csv.DictReader(file))[0])

with open("from_excel.csv", newline="", encoding="utf-8-sig") as file:
    print(list(csv.DictReader(file, delimiter=";"))[0])
```

Output:

```text
{'\ufeffvariety;height': 'A;150'}
{'variety': 'A', 'height': '150'}
```

The first attempt is a mess: one strange column that starts with `\ufeff`, the invisible mark. The second uses the right encoding and separator.

**The direct way.** The `openpyxl` library reads `.xlsx` files. A **library** is a collection of modules written by other people. Colab already has this one. Stage 10 explains installing libraries in VS Code, and Stage 11 covers pandas, which reads Excel files in one line. For now, just look:

```python exercise
from openpyxl import load_workbook

workbook = load_workbook("trial.xlsx", data_only=True)
for row in workbook["Sheet1"].iter_rows(values_only=True):
    print(row)
```

`data_only=True` gives the results of formulas, not the formulas themselves.

## Your own files

- **Colab:** click the folder icon on the left, then the upload icon. Uploaded files are deleted when the session ends.
- **VS Code:** put the file in the same folder as your notebook, or in the folder you opened if you are running a script.

## A full workflow

We'll answer one question: **how much yield do nets protect?** First, get the data:

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

### Step 1: Load

```python
import csv

with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
print(len(rows), "rows loaded")
```

Output:

```text
24 rows loaded
```

### Step 2: Check

```python continue
print("Varieties:", sorted({row["variety"] for row in rows}))
print("Protection:", sorted({row["protection"] for row in rows}))
plot_numbers = [row["plot"] for row in rows]
print("Duplicate plots:", len(plot_numbers) - len(set(plot_numbers)))
```

Output:

```text
Varieties: ['A', 'B', 'C']
Protection: ['net', 'none']
Duplicate plots: 0
```

A set comprehension, in curly braces, lists each different value once. It quickly reveals typing mistakes such as `nett`.

### Step 3: Clean

```python continue
clean = []
removed = []
for row in rows:
    if row["yield_t_ha"] == "":
        removed.append(row["plot"])
    else:
        row["yield_t_ha"] = float(row["yield_t_ha"])
        clean.append(row)
print(f"Kept {len(clean)}, removed plots: {removed}")
```

Output:

```text
Kept 23, removed plots: ['22']
```

### Step 4: Summarise

```python continue
import statistics

summary = []
for protection in ["none", "net"]:
    yields = [row["yield_t_ha"] for row in clean if row["protection"] == protection]
    summary.append(
        {
            "protection": protection,
            "plots": len(yields),
            "mean": round(statistics.mean(yields), 2),
            "sd": round(statistics.stdev(yields), 2),
        }
    )
for line in summary:
    print(line)
```

Output:

```text
{'protection': 'none', 'plots': 12, 'mean': 2.97, 'sd': 0.34}
{'protection': 'net', 'plots': 11, 'mean': 4.25, 'sd': 0.27}
```

### Step 5: Save

```python continue
from pathlib import Path

results = Path("results")
results.mkdir(exist_ok=True)
with open(results / "yield_by_protection.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(summary[0]))
    writer.writeheader()
    writer.writerows(summary)
print((results / "yield_by_protection.csv").read_text(encoding="utf-8"))
```

Output:

```text
protection,plots,mean,sd
none,12,2.97,0.34
net,11,4.25,0.27
```

### Step 6: Interpret

```python continue
difference = summary[1]["mean"] - summary[0]["mean"]
print(f"Plots with nets yielded {difference:.2f} t/ha more")
print(f"That is {difference / summary[0]['mean']:.0%} higher")
```

Output:

```text
Plots with nets yielded 1.28 t/ha more
That is 43% higher
```

Remember that this data is simulated. With real data you would also test whether the difference could be due to chance. Stage 12 covers that.

## Common mistakes

- **Excel changing your data.** It can turn gene names such as `SEPT2` into dates. Check important columns after exporting.
- **Meaning shown only by colour.** A red cell loses its colour in a CSV. Put the meaning in its own column.
- **Removing rows silently.** Always report what you removed and why.

> **Coming from R?** These are the same steps you would follow with `read.csv()`, `subset()`, `aggregate()` and `write.csv()`.

## Practical applications

This is the skeleton of almost every analysis you will do, including one for a thesis.

## Exercises

**Level 1**

1. What happens to Excel colours when you save as CSV?
2. Which encoding removes Excel's invisible mark?

**Level 2**

3. Change the workflow to summarise `bird_damage_pct` instead of yield. Which plot is removed now?
4. Report the mean yield for each **block**. Do the blocks look similar?

## Challenge

5. Turn the workflow into a function `summarise_file(file_name, group_column, value_column)` that returns the summary. Use it to answer two different questions.

## Summary

Export Excel sheets to CSV. Then load, check, clean, summarise, save and interpret.

## Further reading

- [openpyxl documentation](https://openpyxl.readthedocs.io/)
- [statistics](https://docs.python.org/3/library/statistics.html)

[← Previous](05-json-files.md) | [Stage overview](../README.md) | [Next: Stage 05 assessment →](../assessment.md)

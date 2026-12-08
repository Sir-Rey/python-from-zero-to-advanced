# Lesson 7: Automating reports

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/07-automating-reports.ipynb)

## Learning objectives

- Create a formatted Excel file.
- Build a web page report from a template.
- Include charts.

## Introduction

Every Friday you copy numbers into the same report. It takes an hour, and once a month something goes wrong. Let Python write it.

## The idea in plain English

A report is a form with gaps. The form stays the same. The program fills in this week's numbers.

## Why it matters

The report is always on time, always in the same layout, and always matches the data.

## Get the data

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
summary = (
    trial.groupby(["variety", "protection"], as_index=False)
    .agg(plots=("yield_t_ha", "count"), mean_yield=("yield_t_ha", "mean"), damage=("bird_damage_pct", "mean"))
    .round(2)
)
print(summary.shape)
```

Output:

```text
(6, 5)
```

## Excel

### Several sheets

```python continue
with pd.ExcelWriter("report.xlsx", engine="openpyxl") as writer:
    summary.to_excel(writer, sheet_name="Summary", index=False)
    trial.to_excel(writer, sheet_name="All plots", index=False)
print(pd.ExcelFile("report.xlsx").sheet_names)
```

Output:

```text
['Summary', 'All plots']
```

### Make it look good

```python continue
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

workbook = load_workbook("report.xlsx")
sheet = workbook["Summary"]
for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill("solid", fgColor="2E7D32")
for column, width in {"A": 10, "B": 12, "C": 8, "D": 13, "E": 10}.items():
    sheet.column_dimensions[column].width = width
for row in sheet.iter_rows(min_row=2, min_col=4, max_col=5):
    for cell in row:
        cell.number_format = "0.00"
sheet.freeze_panes = "A2"
workbook.save("report.xlsx")
print(sheet["A1"].value, sheet["A1"].font.bold)
```

Output:

```text
variety True
```

Sheets and cells are used as in Excel: `sheet[1]` is row 1, and `freeze_panes` keeps the header visible.

### A formula and a chart

```python continue
from openpyxl.chart import BarChart, Reference

last = sheet.max_row
sheet[f"C{last + 1}"] = f"=SUM(C2:C{last})"
chart = BarChart()
chart.title = "Mean yield (t/ha)"
chart.add_data(Reference(sheet, min_col=4, min_row=1, max_row=last), titles_from_data=True)
chart.set_categories(Reference(sheet, min_col=1, max_col=2, min_row=2, max_row=last))
sheet.add_chart(chart, "G2")
workbook.save("report.xlsx")
print(sheet[f"C{last + 1}"].value)
```

Output:

```text
=SUM(C2:C7)
```

Excel calculates the formula when someone opens the file.

## A web page

### Fill a template

```python
from string import Template

template = Template("Week $week: $plots plots measured, mean damage $damage%.")
print(template.substitute(week=32, plots=24, damage=17.3))
```

Output:

```text
Week 32: 24 plots measured, mean damage 17.3%.
```

### A missing value is an error

```python error continue
template.substitute(week=32)
```

Output:

```text
KeyError: 'plots'
```

That's good. Better a failed report than one with gaps.

### The whole page

```python
from html import escape
from pathlib import Path

import pandas as pd

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{title}</title>
<style>
body {{ font-family: sans-serif; max-width: 700px; margin: 2rem auto; }}
th, td {{ padding: 0.4rem 0.8rem; border-bottom: 1px solid #ccc; text-align: right; }}
</style>
</head>
<body>
<h1>{title}</h1>
<p>{message}</p>
{table}
</body>
</html>"""


def build_page(title, message, data):
    """Return a complete HTML page with a table."""
    return PAGE.format(title=escape(title), message=escape(message), table=data.to_html(index=False, border=0))


data = pd.DataFrame({"variety": ["A", "C"], "gain_t_ha": [1.2, 1.9]})
html = build_page("Trial report", "Nets helped most in C & least in B", data)
Path("report.html").write_text(html, encoding="utf-8")
print("&amp;" in html, html.count("<tr"))
```

Output:

```text
True 3
```

`escape` makes symbols such as `&` and `<` safe. The double `{{ }}` are real braces for the page's style.

### Put a chart inside the page

```python continue
import base64
import io

import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(4, 3))
ax.bar(data["variety"], data["gain_t_ha"])
ax.set_ylabel("Gain (t/ha)")
buffer = io.BytesIO()
fig.savefig(buffer, format="png", bbox_inches="tight")
plt.close(fig)
image = f'<img alt="Gain by variety" src="data:image/png;base64,{base64.b64encode(buffer.getvalue()).decode()}">'
html = html.replace("</body>", image + "</body>")
print(html.count("<img"))
```

Output:

```text
1
```

The picture is stored **inside** the HTML, so you can send a single file.

## More examples

### Sentences from numbers

```python
def describe_change(now, before):
    """Return a sentence about a change."""
    change = now - before
    if abs(change) < 1:
        return f"Damage is stable at {now:.0f}%."
    direction = "up" if change > 0 else "down"
    return f"Damage is {direction} {abs(change):.0f} points to {now:.0f}%."


print(describe_change(24, 15))
print(describe_change(15.2, 15))
```

Output:

```text
Damage is up 9 points to 24%.
Damage is stable at 15%.
```

### Alerts

```python
import pandas as pd

today = pd.DataFrame({"plot": [1, 2, 3], "damage": [8, 31, 45]})
alerts = today[today["damage"] > 30]
if alerts.empty:
    print("No alerts")
else:
    print("Check plots:", ", ".join(map(str, alerts["plot"])))
```

Output:

```text
Check plots: 2, 3
```

### One report for each group

```python
from pathlib import Path

import pandas as pd

data = pd.DataFrame({"farmer": ["Abena", "Musa", "Abena"], "plot": [1, 2, 3], "damage": [10, 5, 20]})
Path("reports").mkdir(exist_ok=True)
for farmer, rows in data.groupby("farmer"):
    text = f"Dear {farmer},\n\nYour mean bird damage was {rows['damage'].mean():.0f}%.\n"
    Path("reports", f"{farmer}.txt").write_text(text, encoding="utf-8")
print(sorted(path.name for path in Path("reports").iterdir()))
print(Path("reports/Abena.txt").read_text(encoding="utf-8"))
```

Output:

```text
['Abena.txt', 'Musa.txt']
Dear Abena,

Your mean bird damage was 15%.
```

### A date in the file name

```python
from datetime import date

print(f"report_{date(2026, 8, 7):%Y-%m-%d}.html")
```

Output:

```text
report_2026-08-07.html
```

In real use, write `date.today()`.

## Sending reports

Python can send email with `smtplib`, but a mistake in a loop can send 500 messages. Safer choices are to save reports in a shared folder, or to create drafts that a person checks and sends.

> **Coming from R?** Quarto and R Markdown with parameters do this well, and Quarto works with Python too.

## Common mistakes

- Overwriting last week's report. Put the date in the name.
- A report that's sent even when the data is missing. Check first, and stop.
- Personal details in a report that goes to everyone.

## Practical applications

Weekly trial updates, feedback letters to farmers and monthly lab statistics.

## Exercises

**Level 1**

1. Why put the date in a report's name?
2. What does `escape` do?

**Level 2**

3. Make an Excel file with one sheet for each variety of the sorghum trial.
4. Add a table of all plots above 40% damage to the HTML report.

## Challenge

5. Write `weekly_report(path, output)`, which reads a CSV, checks it, and writes a dated HTML page with a sentence, a table and a chart. It must refuse to run on an empty file.

## Summary

Use pandas and openpyxl for Excel, and templates for web pages. Check the data before you publish.

## Further reading

- [openpyxl documentation](https://openpyxl.readthedocs.io/)

[← Previous](06-automating-files.md) | [Stage overview](../README.md) | [Next: Scheduling scripts →](08-scheduling.md)

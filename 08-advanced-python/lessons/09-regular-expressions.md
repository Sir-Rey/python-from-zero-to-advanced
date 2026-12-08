# Lesson 9: Regular expressions

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/09-regular-expressions.ipynb)

## Learning objectives

- Describe a text pattern.
- Find, extract, replace and check text.
- Know when simple string methods are enough.

## Introduction

How do you find every sample code such as `GH-2026-014` in a 40-page report? You can't search for the exact text, because each code is different. But they all share a **pattern**.

## The idea in plain English

A **regular expression** (regex) is a wanted poster for text. It doesn't name a person. It describes one: "two capital letters, a dash, four digits".

## Why it matters

Patterns save hours when you work with messy notes, file names, and DNA or protein motifs.

## The main symbols

| Symbol | Matches | Symbol | Meaning |
|---|---|---|---|
| `\d` | A digit | `+` | One or more |
| `\w` | A letter, digit or underscore | `*` | Zero or more |
| `\s` | A space, tab or new line | `?` | Zero or one |
| `.` | Any character | `{3}` | Exactly 3 |
| `[ATGC]` | One of these | `{2,4}` | From 2 to 4 |
| `[^ATGC]` | Anything except these | `^` and `$` | Start and end |

Write patterns as raw strings, `r"..."`, so that Python leaves the backslashes alone.

## Simple examples

### Find the first match

```python
import re

note = "Sample GH-2026-014 was taken from plot 7"
match = re.search(r"[A-Z]{2}-\d{4}-\d{3}", note)
print(match.group())
```

Output:

```text
GH-2026-014
```

**The pattern:** two capital letters, a dash, four digits, a dash, three digits. `.group()` gives the text that matched.

### No match gives None

```python
import re

match = re.search(r"\d+", "no numbers here")
print(match)
if match is None:
    print("Nothing found")
```

Output:

```text
None
Nothing found
```

### Find them all

```python
import re

note = "Heights: 142, 165 and 158.5 cm"
print(re.findall(r"\d+", note))
print(re.findall(r"\d+\.?\d*", note))
```

Output:

```text
['142', '165', '158', '5']
['142', '165', '158.5']
```

The first pattern cuts 158.5 in two. The second allows an optional point (`\.?`) and more digits (`\d*`). A plain `.` means "any character", so a real point needs a backslash.

## More examples

### Take out the parts with groups

```python
import re

match = re.search(r"([A-Z]{2})-(\d{4})-(\d{3})", "GH-2026-014")
print(match.groups())
country, year, number = match.groups()
print(int(year) + 1)
```

Output:

```text
('GH', '2026', '014')
2027
```

Round brackets mark the parts you want.

### Groups with names

```python
import re

pattern = r"(?P<date>\d{4}-\d{2}-\d{2})_plot(?P<plot>\d+)\.jpg"
for name in ["2026-06-14_plot3.jpg", "notes.txt", "2026-06-15_plot12.jpg"]:
    match = re.search(pattern, name)
    if match:
        print(match["date"], int(match["plot"]))
```

Output:

```text
2026-06-14 3
2026-06-15 12
```

`(?P<plot>...)` gives a group a name. This is a great way to read information from image file names.

### Check a whole string

```python
import re

for code in ["GH-001", "gh-001", "GH-0011", "x GH-001"]:
    print(code, bool(re.fullmatch(r"[A-Z]{2}-\d{3}", code)))
```

Output:

```text
GH-001 True
gh-001 False
GH-0011 False
x GH-001 False
```

`fullmatch` needs the **entire** string to fit.

### Replace

```python
import re

print(re.sub(r"\s+", " ", "too    many\n  spaces"))
print(re.sub(r"[^ATGC]", "", "ATG-CC 12 TA"))
print(re.sub(r"(\d+)/(\d+)/(\d+)", r"\3-\2-\1", "Planted 14/06/2026"))
```

Output:

```text
too many spaces
ATGCCTA
Planted 2026-06-14
```

In the last line, `\3-\2-\1` puts the three groups back in a new order.

### Split on several separators

```python
import re

print(re.split(r"[,;]\s*", "maize, rice;sorghum,  millet"))
```

Output:

```text
['maize', 'rice', 'sorghum', 'millet']
```

### Either, and ignoring capitals

```python
import re

notes = ["Rust on leaf 3", "healthy", "Leaf BLIGHT seen", "birds"]
print([note for note in notes if re.search(r"rust|blight", note, re.IGNORECASE)])
```

Output:

```text
['Rust on leaf 3', 'Leaf BLIGHT seen']
```

### Find positions in DNA

```python
import re

sequence = "CCATGAAATTTTAGGCATGCCCTGA"
for match in re.finditer(r"ATG(?:[ATGC]{3})*?(?:TAA|TAG|TGA)", sequence):
    print(match.start(), match.group())
```

Output:

```text
2 ATGAAATTTTAG
16 ATGCCCTGA
```

This finds simple open reading frames: a start codon (`ATG`), then groups of three bases, up to the first stop codon. `(?:...)` groups without capturing. `*?` means "as few as possible".

### Greedy or not

```python
import re

text = "<b>rust</b> and <b>blight</b>"
print(re.findall(r"<b>.*</b>", text))
print(re.findall(r"<b>.*?</b>", text))
```

Output:

```text
['<b>rust</b> and <b>blight</b>']
['<b>rust</b>', '<b>blight</b>']
```

`.*` grabs as much as it can, and `.*?` stops at the first chance.

### Reuse and explain a pattern

```python
import re

TEMPERATURE = re.compile(
    r"""
    (-?\d+(?:\.\d+)?)   # the number, perhaps negative or with decimals
    \s*                 # optional spaces
    (C|F)\b             # the unit
    """,
    re.VERBOSE,
)
print(TEMPERATURE.findall("From -2 C to 31.5C, or 88 F"))
```

Output:

```text
[('-2', 'C'), ('31.5', 'C'), ('88', 'F')]
```

`re.VERBOSE` allows spaces and comments inside the pattern.

## When not to use regex

```python
name = "leaf_01.jpg"
print(name.endswith(".jpg"), "leaf" in name, name.split("_"))
```

Output:

```text
True True ['leaf', '01.jpg']
```

If a string method does the job, use it.

> **Coming from R?** `re.findall` is like `str_extract_all()`, and `re.sub` is like `gsub()`. R needs `"\\d"`, while Python's raw string is `r"\d"`.

## Common mistakes

- **Calling `.group()` on `None`.** Check that there was a match first.
- **Forgetting the `r`** in front of the string.
- **One giant pattern.** Two small steps are easier to read and test.

## Practical applications

Reading details from image names, cleaning survey answers and searching sequences for motifs.

## Exercises

**Level 1**

1. What does `\d{2}` match?
2. Which function checks the whole string: `search` or `fullmatch`?

**Level 2**

3. Get all the plot numbers from `"Plots 3, 12 and 7 were flooded"` as integers.
4. Check whether a string is a valid time from `00:00` to `23:59`.

## Challenge

5. Turn each line of `"A1: 4.2 t/ha"`, `"B12 : 3 t/ha"` and `"broken line"` into a `(plot, yield)` tuple, and report the lines that don't fit.

## Summary

Regex describes patterns. Use `search` to find, groups to extract, `sub` to replace and `fullmatch` to check.

## Further reading

- [Regular Expression HOWTO](https://docs.python.org/3/howto/regex.html)
- [regex101](https://regex101.com/) (test patterns, and choose the Python flavour)

[← Previous](08-type-hints-and-enums.md) | [Stage overview](../README.md) | [Next: Dates and times →](10-dates-and-times.md)

# Lesson 4: Clean code: PEP 8 and Ruff

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/04-clean-code.ipynb)

## Learning objectives

- Follow Python's main style rules.
- Format code and find problems with Ruff.
- Improve code without changing what it does.

## Introduction

Code is read far more often than it is written. Clean code lets a reader think about the problem and not about the spacing.

## The idea in plain English

**PEP 8** is Python's style guide, like the house style of a journal. A **formatter** lays out your code automatically, as a typesetter would. A **linter** points out suspicious things, as a proofreader would. **Ruff** does both.

## Why it matters

With automatic formatting, nobody argues about style, and real changes are easy to see.

## PEP 8 in one table

| Thing | Style | Example |
|---|---|---|
| Variables and functions | `snake_case` | `plant_height` |
| Classes | `CapWords` | `SoilSample` |
| Constants | `CAPITALS` | `MAX_HEIGHT_CM` |
| Indentation | 4 spaces | |
| Around functions | 2 blank lines | |
| Imports | At the top: standard library, then others, then your own | |

## Use Ruff in VS Code

1. Install the **Ruff** extension, published by **Astral Software**.
2. Open Settings, search for **format on save** and tick it.
3. Open a Python file, press `Ctrl+Shift+P`, choose **Format Document With**, then **Configure Default Formatter**, then **Ruff**.

Now your code is tidied each time you save, and problems are underlined. In the terminal, use `ruff format .` and `ruff check .`.

### See what it does

This cell runs Ruff on some messy code. (In a notebook, first run `%pip install ruff`.)

```python
import subprocess
import sys
from pathlib import Path

Path("messy.py").write_text("x=1\nif x==1 :\n  print( 'one',x )\n", encoding="utf-8")
subprocess.run([sys.executable, "-m", "ruff", "format", "--quiet", "--isolated", "messy.py"])
print(Path("messy.py").read_text(encoding="utf-8"))
```

Output:

```text
x = 1
if x == 1:
    print("one", x)
```

### Find problems

```python
import subprocess
import sys
from pathlib import Path

Path("problem.py").write_text("import os\n\nprint(total)\n", encoding="utf-8")
command = [sys.executable, "-m", "ruff", "check", "--isolated", "--output-format=concise", "problem.py"]
result = subprocess.run(command, capture_output=True, text=True)
for code in ["F401", "F821"]:
    print(code, code in result.stdout)
```

Output:

```text
F401 True
F821 True
```

Without running the program, Ruff spotted an import that is never used (F401) and a name that doesn't exist (F821).

## Better names

```python
def f(x, y):
    return x / y * 100


def germination_percent(germinated, planted):
    return germinated / planted * 100


print(f(46, 50), germination_percent(46, 50))
```

Output:

```text
92.0 92.0
```

They do the same, but only one explains itself.

## More examples: refactoring

**Refactoring** means improving code without changing what it does. Keep tests nearby, to prove that nothing broke.

### Replace magic numbers

```python
def yield_before(kg, m2):
    return kg / 1000 / (m2 / 10000)


KG_PER_TONNE = 1000
M2_PER_HECTARE = 10_000


def yield_after(grain_kg, area_m2):
    return (grain_kg / KG_PER_TONNE) / (area_m2 / M2_PER_HECTARE)


assert yield_before(6.3, 15) == yield_after(6.3, 15)
print("same result")
```

Output:

```text
same result
```

### Return early

```python
def before(height):
    if height is not None:
        if height > 0:
            if height < 400:
                return "valid"
            else:
                return "too tall"
        else:
            return "not positive"
    else:
        return "missing"


def after(height):
    if height is None:
        return "missing"
    if height <= 0:
        return "not positive"
    if height >= 400:
        return "too tall"
    return "valid"


for height in [None, -5, 150, 999]:
    assert before(height) == after(height)
print("same results")
```

Output:

```text
same results
```

### One function, one job

```python
def report_before(texts):
    total = 0
    count = 0
    for text in texts:
        if text != "":
            total += float(text)
            count += 1
    print(f"Mean: {total / count:.1f}")


def parse(texts):
    return [float(text) for text in texts if text != ""]


def mean(values):
    return sum(values) / len(values)


report_before(["4", "", "6"])
print(f"Mean: {mean(parse(['4', '', '6'])):.1f}")
```

Output:

```text
Mean: 5.0
Mean: 5.0
```

The new pieces can be tested and reused separately.

### Remove repetition

```python
def classify_before(damage):
    if damage < 5:
        return "none"
    elif damage < 20:
        return "low"
    elif damage < 50:
        return "medium"
    else:
        return "high"


CLASSES = [(5, "none"), (20, "low"), (50, "medium")]


def classify_after(damage):
    return next((label for limit, label in CLASSES if damage < limit), "high")


assert all(classify_before(n) == classify_after(n) for n in range(101))
print("101 tests passed")
```

Output:

```text
101 tests passed
```

The limits are now data, so they could even come from a settings file.

### Say it the Python way

```python
heights = [142, 165, 158]

tall = []
for i in range(len(heights)):
    if heights[i] > 150:
        tall.append(heights[i])

print(tall == [height for height in heights if height > 150])
```

Output:

```text
True
```

## A checklist before you share code

- [ ] Names explain themselves and include units.
- [ ] Each function does one thing, and fits on the screen.
- [ ] There is no copied and pasted code.
- [ ] Comments say **why**.
- [ ] Old, commented-out code is gone.
- [ ] Ruff reports nothing.

## Common mistakes

- **Refactoring and adding features at the same time.** Do one, test and commit. Then do the other.
- **Being too clever.** A short puzzle isn't clean code.

> **Coming from R?** Ruff does the jobs of `styler` and `lintr`.

## Practical applications

Preparing thesis code for GitHub, and reading other people's code without a headache.

## Exercises

**Level 1**

1. Fix the names: `class soil_sample`, `def GetHeight()`, `maxheight = 400` (a constant).
2. What is the difference between a formatter and a linter?

**Level 2**

3. Run Ruff on one of your own projects. Fix what it finds.
4. Refactor this, and prove with `assert` that it gives the same results:

```python exercise
def g(l):
    r = []
    for i in range(0, len(l)):
        if l[i] != None:
            if l[i] > 0:
                r.append(l[i] * 0.01)
    return r
```

## Challenge

5. Take your longest function from any earlier project. Split it until no function is longer than 15 lines, with the tests still passing.

## Summary

Let Ruff handle layout and simple mistakes. You handle names, small functions and clear structure.

## Further reading

- [PEP 8](https://peps.python.org/pep-0008/)
- [Ruff documentation](https://docs.astral.sh/ruff/)

[← Previous](03-project-structure.md) | [Stage overview](../README.md) | [Next: Testing with pytest →](05-testing-with-pytest.md)

# Cheat sheet: Stages 00 to 10

| Task | Colab or notebook | Script in VS Code |
|---|---|---|
| Run | `Shift+Enter` | ▷ at the top right |
| Stop | ■ beside the cell | `Ctrl+C` in the terminal panel |
| Save | File > Save a copy in Drive (Colab) | `Ctrl+S` |

```python
# Values
count = 12
height_cm = 158.5
crop = "Sorghum"
is_ready = True

# Arithmetic
print(17 / 5, 17 // 5, 17 % 5, 2 ** 3)

# Text
print(crop[0], crop[-1], crop[0:4], len(crop))
print(crop.upper(), crop.count("o"), crop.replace("S", "s"))
print(f"{crop}: {height_cm:.1f} cm")

# Convert
print(int("12"), float("3.5"), str(12))

# Decide
if count > 10 and is_ready:
    print("Go")
elif count == 10:
    print("Almost")
else:
    print("Wait")

# Repeat
for number in range(1, 4):
    print(number)

while count > 10:
    count -= 1
```

Output:

```text
3.4 3 2 8
S m Sorg 7
SORGHUM 1 sorghum
Sorghum: 158.5 cm
12 3.5 12
Go
1
2
3
```

## Collections and functions

```python
# Containers
heights = [142, 165, 158]
location = (5.65, -0.19)
yields = {"A": 4.2, "B": 3.6}
species = {"aphid", "moth"}

heights.append(171)
yields["C"] = 5.0
print(heights[:2], yields.get("Z", 0), "moth" in species)
print(sorted(heights, reverse=True), sum(heights), max(heights))
print([height / 100 for height in heights if height > 160])

for number, height in enumerate(heights[:2], start=1):
    print(number, height)
for variety, value in yields.items():
    print(variety, value)


# Functions
def plot_area(length_m, width_m=3):
    """Return the area in square metres."""
    return length_m * width_m


assert plot_area(5) == 15
print(plot_area(5, width_m=2))
print(max(yields.items(), key=lambda pair: pair[1]))
```

Output:

```text
[142, 165] 0 True
[171, 165, 158, 142] 636 171
[1.65, 1.71]
1 142
2 165
A 4.2
B 3.6
C 5.0
10
('C', 5.0)
```

## Files, errors and classes

```python
import csv
import json
from dataclasses import dataclass
from pathlib import Path

# Text
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Plot 1\n")
with open("notes.txt", encoding="utf-8") as file:
    for line in file:
        print(line.strip())

# CSV
with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))
print(len(rows), rows[0]["variety"])

# JSON and folders
Path("results").mkdir(exist_ok=True)
path = Path("results") / "mean.json"
path.write_text(json.dumps({"mean": 4.2}), encoding="utf-8")
print(json.loads(path.read_text(encoding="utf-8")))

# Errors
try:
    height = float("tall")
except ValueError as error:
    print("Problem:", error)


# Classes
@dataclass
class Plot:
    name: str
    area_m2: float

    def hectares(self):
        return self.area_m2 / 10_000


plot = Plot("A1", 15)
print(plot, plot.hectares())
```

Output:

```text
Plot 1
24 A
{'mean': 4.2}
Problem: could not convert string to float: 'tall'
Plot(name='A1', area_m2=15) 0.0015
```

## Advanced tools

```python
import copy
import re
from collections import Counter, defaultdict, deque
from datetime import date, timedelta
from functools import wraps
from itertools import combinations

print(copy.deepcopy([[1], [2]]))
first, *rest = [1, 2, 3]
print(first, rest)
print(re.findall(r"\d+", "plots 3 and 12"))
print(date(2026, 6, 14) + timedelta(days=21))
print(Counter("GATTACA").most_common(1), list(combinations("ABC", 2)))

groups = defaultdict(list)
groups["A"].append(4.2)
queue = deque([1, 2])
print(dict(groups), queue.popleft())


def countdown(n):
    while n:
        yield n
        n -= 1


def show_name(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        print("calling", function.__name__)
        return function(*args, **kwargs)

    return wrapper


@show_name
def total(values: list[float]) -> float:
    return sum(values)


print(total(list(countdown(3))))
```

Output:

```text
[[1], [2]]
1 [2, 3]
['3', '12']
2026-07-05
[('A', 3)] [('A', 'B'), ('A', 'C'), ('B', 'C')]
{'A': [4.2]} 1
calling total
6
```

| Job | Command |
|---|---|
| Install a package | `python -m pip install pandas` |
| Run tests | `python -m pytest` |
| Tidy and check code | `ruff format .` and `ruff check .` |
| New branch | `git switch --create my-branch` |

## Errors

| Error | Usual cause |
|---|---|
| `SyntaxError` | Missing bracket, quotation mark or colon |
| `IndentationError` | Wrong spaces at the start of a line |
| `NameError` | Misspelled name, or used before it was set |
| `TypeError` | Mixing types, such as text + number |
| `ValueError` | Converting unsuitable text, such as `int("3.5")` |
| `IndexError` | Position doesn't exist |
| `KeyError` | Key isn't in the dictionary |
| `AttributeError` | That value has no such method or attribute |
| `FileNotFoundError` | Wrong name or folder |
| `AssertionError` | An `assert` test failed |
| `ZeroDivisionError` | Dividing by zero |

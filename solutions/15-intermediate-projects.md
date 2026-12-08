# Solutions: intermediate projects

Finish your own version first. These are examples, not the only right answers.

## Project 6: Statistics calculator

<details><summary>Show solution</summary>

```python
import math


def mean(values):
    """Return the mean."""
    if not values:
        raise ValueError("at least one value is needed")
    return sum(values) / len(values)


def median(values):
    """Return the middle value, or the mean of the middle two."""
    if not values:
        raise ValueError("at least one value is needed")
    ordered = sorted(values)
    middle = len(ordered) // 2
    if len(ordered) % 2 == 1:
        return ordered[middle]
    return (ordered[middle - 1] + ordered[middle]) / 2


def modes(values):
    """Return the most common value or values, sorted."""
    if not values:
        raise ValueError("at least one value is needed")
    counts = {}
    for value in values:
        counts[value] = counts.get(value, 0) + 1
    highest = max(counts.values())
    return sorted(value for value, count in counts.items() if count == highest)


def variance(values):
    """Return the sample variance."""
    if len(values) < 2:
        raise ValueError("at least two values are needed")
    centre = mean(values)
    return sum((value - centre) ** 2 for value in values) / (len(values) - 1)


def sd(values):
    """Return the sample standard deviation."""
    return math.sqrt(variance(values))


def standard_error(values):
    """Return the standard error of the mean."""
    return sd(values) / math.sqrt(len(values))


def describe(values):
    """Print a small report."""
    print(f"n       {len(values)}")
    print(f"mean    {mean(values):.1f}")
    print(f"median  {median(values)}")
    print(f"modes   {modes(values)}")
    print(f"sd      {sd(values):.1f}")
    print(f"se      {standard_error(values):.1f}")


describe([142, 150, 150, 158, 165])
```

Output:

```text
n       5
mean    153.0
median  150
modes   [150]
sd      8.8
se      3.9
```

**Why it's built this way.** Each function rests on an earlier one, so a correction to `variance` also corrects `sd` and `standard_error`. We store the mean in `centre` before the loop, because working it out again for every value would be wasteful.

</details>

## Project 7: CSV analyser

<details><summary>Show solution</summary>

```python
import csv


def load_rows(path):
    """Read a CSV file into a list of dictionaries."""
    with open(path, newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))
    if not rows:
        raise ValueError(f"{path} has no rows")
    return rows


def is_number(text):
    """Return True if the text can be read as a number."""
    try:
        float(text)
    except ValueError:
        return False
    return True


def column_type(values):
    """Return "number", "text" or "empty"."""
    present = [value for value in values if value.strip() != ""]
    if not present:
        return "empty"
    if all(is_number(value) for value in present):
        return "number"
    return "text"


def summarise_column(values):
    """Return a dictionary that describes one column."""
    present = [value for value in values if value.strip() != ""]
    summary = {"type": column_type(values), "missing": len(values) - len(present)}
    if summary["type"] == "number":
        numbers = [float(value) for value in present]
        summary["min"] = min(numbers)
        summary["mean"] = sum(numbers) / len(numbers)
        summary["max"] = max(numbers)
    elif summary["type"] == "text":
        summary["unique"] = len(set(present))
    return summary


def analyse(path):
    """Print a summary of every column."""
    rows = load_rows(path)
    print(f"{len(rows)} rows, {len(rows[0])} columns")
    for name in rows[0]:
        summary = summarise_column([row[name] for row in rows])
        line = f"{name:<16} {summary['type']:<7} missing {summary['missing']}"
        if summary["type"] == "number":
            line += f"  min {summary['min']:g}, mean {summary['mean']:.2f}, max {summary['max']:g}"
        elif summary["type"] == "text":
            line += f"  {summary['unique']} different values"
        print(line)


analyse("sorghum_trial.csv")
```

Output:

```text
24 rows, 7 columns
plot             number  missing 0  min 1, mean 12.50, max 24
block            number  missing 0  min 1, mean 2.50, max 4
variety          text    missing 0  3 different values
protection       text    missing 0  2 different values
height_cm        number  missing 1  min 133, mean 151.74, max 175
bird_damage_pct  number  missing 1  min 2, mean 17.30, max 44
yield_t_ha       number  missing 1  min 2.4, mean 3.58, max 4.7
```

**Why it's built this way.** No column name appears in the functions, so the tool works on any file. `utf-8-sig` also copes with files from Excel. The `:g` format drops unneeded zeros, so 133.0 shows as 133.

</details>

## Project 8: Student records

<details><summary>Show solution</summary>

<!-- stdin: add|S1|Ama Mensah|score|S1|Genetics|140|list|quit -->
```python
import json
from dataclasses import asdict, dataclass, field
from pathlib import Path


class RecordError(Exception):
    """A change that the record book can't make."""


@dataclass
class Student:
    student_id: str
    name: str
    scores: dict = field(default_factory=dict)

    def average(self):
        """Return the average score, or None."""
        if not self.scores:
            return None
        return sum(self.scores.values()) / len(self.scores)


class RecordBook:
    """All students, by ID."""

    def __init__(self):
        self.students = {}

    def add(self, student_id, name):
        if student_id in self.students:
            raise RecordError(f"{student_id} already exists")
        self.students[student_id] = Student(student_id, name)

    def set_score(self, student_id, course, score):
        if student_id not in self.students:
            raise RecordError(f"no student with ID {student_id}")
        if not 0 <= score <= 100:
            raise RecordError("score must be from 0 to 100")
        self.students[student_id].scores[course] = score

    def search(self, text):
        return [s for s in self.students.values() if text.lower() in s.name.lower()]

    def save(self, path):
        data = [asdict(student) for student in self.students.values()]
        path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path):
        book = cls()
        if path.exists():
            for data in json.loads(path.read_text(encoding="utf-8")):
                student = Student(**data)
                book.students[student.student_id] = student
        return book


def run_menu(path):
    """Ask for commands until the user quits."""
    book = RecordBook.load(path)
    while True:
        command = input("add, score, list or quit? ").strip().lower()
        try:
            if command == "quit":
                break
            elif command == "add":
                book.add(input("ID: "), input("Name: "))
            elif command == "score":
                book.set_score(input("ID: "), input("Course: "), float(input("Score: ")))
            elif command == "list":
                for student in book.search(""):
                    average = student.average()
                    text = "no scores" if average is None else f"{average:.1f}"
                    print(f"{student.student_id} {student.name}: {text}")
            else:
                print("Unknown command")
            book.save(path)
        except RecordError as error:
            print("Problem:", error)
        except ValueError:
            print("Problem: the score must be a number")


run_menu(Path("records.json"))
```

Output (including what the user typed):

```text
add, score, list or quit? add
ID: S1
Name: Ama Mensah
add, score, list or quit? score
ID: S1
Course: Genetics
Score: 140
Problem: score must be from 0 to 100
add, score, list or quit? list
S1 Ama Mensah: no scores
add, score, list or quit? quit
```

**Why it's built this way.** `RecordBook` never uses `input` or `print`, so it can be tested without typing anything, and could get a graphical window later. An empty search text matches every name, so `search("")` lists everyone. The line with `text = ... if ... else ...` is a short form of `if`/`else` that chooses between two values.

</details>

## Project 9: File organiser

<details><summary>Show solution</summary>

```python
from pathlib import Path

CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".tif"},
    "data": {".csv", ".xlsx", ".json"},
    "documents": {".txt", ".pdf", ".docx", ".md"},
}


def category(path):
    """Return the name of the subfolder for a file."""
    for name, endings in CATEGORIES.items():
        if path.suffix.lower() in endings:
            return name
    return "other"


def free_path(path, taken):
    """Return the path, with a number added if the name is in use."""
    candidate = path
    number = 2
    while candidate.exists() or candidate in taken:
        candidate = path.with_name(f"{path.stem}_{number}{path.suffix}")
        number += 1
    return candidate


def make_plan(folder):
    """Return (old path, new path) for each file. Nothing is moved."""
    plan = []
    taken = set()
    for path in sorted(folder.iterdir()):
        if path.is_file():
            target = free_path(folder / category(path) / path.name, taken)
            taken.add(target)
            plan.append((path, target))
    return plan


def organise(folder, dry_run=True):
    """Print the plan, and move the files unless it is a dry run."""
    for old, new in make_plan(folder):
        print(f"{old.name} -> {new.parent.name}/{new.name}")
        if not dry_run:
            new.parent.mkdir(exist_ok=True)
            old.rename(new)
    if dry_run:
        print("Dry run: nothing was moved")


practice = Path("practice")
practice.mkdir(exist_ok=True)
for name in ["leaf.JPG", "trial.csv", "notes.txt", "mystery.xyz"]:
    (practice / name).write_text(name, encoding="utf-8")
organise(practice)
```

Output:

```text
leaf.JPG -> images/leaf.JPG
mystery.xyz -> other/mystery.xyz
notes.txt -> documents/notes.txt
trial.csv -> data/trial.csv
Dry run: nothing was moved
```

**Why it's built this way.** The safe choice is the default: you must ask for `dry_run=False` to move anything. `free_path` guarantees that no file replaces another. Only files directly in the folder are touched, so running it twice does no harm.

</details>

## Project 10: Dataset explorer

<details><summary>Show solution</summary>

```python
import csv

MEASUREMENTS = ["height_cm", "bird_damage_pct", "yield_t_ha"]


class TrialData:
    """Rows from a field trial, with tools to explore them."""

    def __init__(self, rows, columns):
        self.rows = rows
        self.columns = columns

    @classmethod
    def from_csv(cls, path):
        """Load a trial. Empty measurements become None."""
        with open(path, newline="", encoding="utf-8") as file:
            rows = list(csv.DictReader(file))
        for row in rows:
            for column in MEASUREMENTS:
                row[column] = float(row[column]) if row[column] != "" else None
        return cls(rows, list(rows[0]))

    def __len__(self):
        return len(self.rows)

    def _check(self, column):
        if column not in self.columns:
            raise ValueError(f"no column {column!r}. Choose from: {', '.join(self.columns)}")

    def where(self, column, value):
        """Return a new TrialData with only the matching rows."""
        self._check(column)
        return TrialData([row for row in self.rows if row[column] == value], self.columns)

    def mean(self, column):
        """Return the mean, ignoring missing values, or None."""
        self._check(column)
        values = [row[column] for row in self.rows if row[column] is not None]
        if not values:
            return None
        return sum(values) / len(values)

    def group_mean(self, group_column, value_column):
        """Return the mean of one column for each group in another."""
        self._check(group_column)
        groups = sorted({row[group_column] for row in self.rows})
        return {group: self.where(group_column, group).mean(value_column) for group in groups}


def report(trial):
    """Compare plots with and without nets, for each variety."""
    print("Variety  Protection  Damage %  Yield t/ha")
    for variety in ["A", "B", "C"]:
        for protection in ["none", "net"]:
            group = trial.where("variety", variety).where("protection", protection)
            damage = group.mean("bird_damage_pct")
            print(f"{variety:<9}{protection:<12}{damage:>8.1f}{group.mean('yield_t_ha'):>12.2f}")


report(TrialData.from_csv("sorghum_trial.csv"))
```

Output:

```text
Variety  Protection  Damage %  Yield t/ha
A        none            31.2        2.92
A        net              4.5        4.15
B        none            18.3        3.35
B        net              3.0        4.00
C        none            40.5        2.62
C        net              6.5        4.55
```

**Why it's built this way.** `where` returns a new `TrialData` and leaves the original alone, so filters can be chained safely. The class also stores the column names, because an empty result has no rows to read them from. In the starter code, `__init__` took only `rows`. Adding a parameter when you discover you need it is a normal part of design.

**Questions**

1. Variety C.
2. Variety C, by about 1.9 t/ha.
3. Perhaps birds find its panicles harder to reach or see, or its grain is less attractive. This trial can't prove any of these, because B differs from the others in more than height.
4. Plot 10 (height), plot 15 (damage) and plot 22 (yield). Each group still has at least three plots, but with so few, one missing value can shift a mean noticeably.

Remember that the data is simulated, so these are answers about the exercise and not about real sorghum.

</details>

## Project 11: Visualisation report

<details><summary>Show solution</summary>

```python
import matplotlib.pyplot as plt
import pandas as pd

STYLES = {"none": ("#D55E00", "o", "no net"), "net": ("#0072B2", "^", "net")}


def prepare(path):
    """Load the trial and drop plots without a yield."""
    return pd.read_csv(path).dropna(subset=["yield_t_ha"])


def gains(data):
    """Return the extra yield from nets for each variety, largest first."""
    means = data.pivot_table(index="variety", columns="protection", values="yield_t_ha")
    return (means["net"] - means["none"]).sort_values(ascending=False)


def draw_report(data):
    """Return a figure with all plots and the gain from nets."""
    fig, (left, right) = plt.subplots(1, 2, figsize=(9, 4))
    varieties = sorted(data["variety"].unique())
    for shift, (protection, (colour, marker, label)) in zip([-0.1, 0.1], STYLES.items()):
        group = data[data["protection"] == protection]
        positions = [varieties.index(variety) + shift for variety in group["variety"]]
        left.scatter(positions, group["yield_t_ha"], color=colour, marker=marker, label=label)
    left.set_xticks(range(len(varieties)), varieties)
    left.set(xlabel="Variety", ylabel="Yield (t/ha)", ylim=(0, None))
    left.legend()

    extra = gains(data)
    bars = right.bar(extra.index, extra, color="#0072B2")
    right.bar_label(bars, fmt="+%.1f")
    right.set(xlabel="Variety", ylabel="Extra yield with nets (t/ha)", ylim=(0, extra.max() * 1.2))
    fig.suptitle("Nets raise yield in every variety, most of all in C")
    fig.tight_layout()
    return fig


data = prepare("sorghum_trial.csv")
figure = draw_report(data)
figure.savefig("report.png", dpi=300)
print(gains(data).round(2).to_dict())
```

Output:

```text
{'C': 1.92, 'A': 1.23, 'B': 0.65}
```

**Why it's built this way.** The left panel shows the evidence: every plot, with nothing hidden. The right panel gives the answer. The title says what to conclude, so nobody has to work it out. Blue and orange are safe for most colour-blind readers, and the markers still differ in black and white.

**Text for farmers.** "Nets kept the birds away and raised the harvest in all three varieties. Variety C gained most: almost two tonnes more per hectare. Variety B loses least without nets, so it is the better choice if you can't afford them."

With real data, add how large the trial was and in which season it took place.

</details>

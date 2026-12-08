# Solutions: Stage 05

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: Writing files

<details><summary>Show answers</summary>

1. `"a"`.
2. `AB`, on one line. `.write` doesn't add `\n`.
3. An f-string turns the numbers into text:

```python
with open("squares.txt", "w", encoding="utf-8") as file:
    for n in range(1, 6):
        file.write(f"{n} {n**2}\n")

with open("squares.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
1 1
2 4
3 9
4 16
5 25
```

4. Mode `"a"` keeps the earlier lines:

```python
def log(message):
    """Add one line to log.txt."""
    with open("log.txt", "a", encoding="utf-8") as file:
        file.write(f"{message}\n")


log("Started")
log("Plot 1 done")
log("Finished")
with open("log.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
Started
Plot 1 done
Finished
```

5. `print(..., file=file)` suits reports:

```python
def save_report(file_name, yields):
    """Save a small yield report."""
    with open(file_name, "w", encoding="utf-8") as file:
        print("YIELD REPORT", file=file)
        for variety, value in yields.items():
            print(f"{variety:<8}{value:>6.2f}", file=file)
        print(f"{'Mean':<8}{sum(yields.values()) / len(yields):>6.2f}", file=file)


save_report("yields.txt", {"A": 4.2, "B": 3.6})
with open("yields.txt", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
YIELD REPORT
A         4.20
B         3.60
Mean      3.90
```

</details>

## Lesson 2: Reading files

<details><summary>Show answers</summary>

1. A string, usually ending in `\n`.
2. `['a', 'b', 'c']`.
3 and 4. `sum(1 for line in file)` adds 1 for each line:

```python
with open("yields.txt", "w", encoding="utf-8") as file:
    file.write("A 4.2\nB 3.6\nC 5.0\n")

yields = {}
with open("yields.txt", encoding="utf-8") as file:
    for line in file:
        variety, value = line.split()
        yields[variety] = float(value)
print(yields)

with open("yields.txt", encoding="utf-8") as file:
    print(sum(1 for line in file))
```

Output:

```text
{'A': 4.2, 'B': 3.6, 'C': 5.0}
3
```

5. The reading goes into a function, and the reporting stays outside:

```python
def read_fasta(file_name):
    """Return a dictionary of sequence names and sequences."""
    sequences = {}
    name = None
    with open(file_name, encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if line.startswith(">"):
                name = line[1:]
                sequences[name] = ""
            elif line != "":
                sequences[name] += line
    return sequences


with open("genes.fasta", "w", encoding="utf-8") as file:
    file.write(">gene1\nATGC\nGGTA\n\n>gene2\nTTAA\n")

for name, sequence in read_fasta("genes.fasta").items():
    gc_percent = (sequence.count("G") + sequence.count("C")) / len(sequence) * 100
    print(f"{name}: {len(sequence)} bases, {gc_percent:.1f}% GC")
```

Output:

```text
gene1: 8 bases, 50.0% GC
gene2: 4 bases, 0.0% GC
```

</details>

## Lesson 3: Paths and folders

<details><summary>Show answers</summary>

1. `leaf_01` and `.png`.
2. `glob` looks in one folder. `rglob` also looks in its subfolders.
3 and 4. The stem `S4` without its first letter is the number:

```python
from pathlib import Path

folder = Path("samples")
folder.mkdir(exist_ok=True)
for number in range(1, 6):
    (folder / f"S{number}.txt").write_text("", encoding="utf-8")

for path in sorted(folder.glob("S*.txt")):
    if int(path.stem[1:]) > 3:
        print(path.name)
```

Output:

```text
S4.txt
S5.txt
```

5. Keep counting until a name is free:

```python
from pathlib import Path


def next_free_name(folder, stem, suffix):
    """Return the first path that doesn't exist yet."""
    path = Path(folder) / f"{stem}{suffix}"
    number = 2
    while path.exists():
        path = Path(folder) / f"{stem}_{number}{suffix}"
        number += 1
    return path


for _ in range(3):
    path = next_free_name(".", "result", ".csv")
    path.write_text("", encoding="utf-8")
    print(path.name)
```

Output:

```text
result.csv
result_2.csv
result_3.csv
```

`_` is a common name for a loop variable you don't need.

</details>

## Lesson 4: CSV files

<details><summary>Show answers</summary>

1. A string.
2. So that the raw data stays unchanged, and you can always start again.
3 and 4. Leave out missing yields before looking for the largest:

```python
import csv

with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

with_yield = [row for row in rows if row["yield_t_ha"] != ""]
best = max(with_yield, key=lambda row: float(row["yield_t_ha"]))
print(f"Plot {best['plot']}: {best['yield_t_ha']} t/ha")

net_plots = [row for row in rows if row["protection"] == "net"]
with open("net_plots.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=list(rows[0]))
    writer.writeheader()
    writer.writerows(net_plots)
print(len(net_plots), "plots saved")
```

Output:

```text
Plot 24: 4.7 t/ha
12 plots saved
```

5. Use a tuple of variety and protection as the key:

```python
import csv

with open("sorghum_trial.csv", newline="", encoding="utf-8") as file:
    rows = list(csv.DictReader(file))

groups = {}
for row in rows:
    if row["bird_damage_pct"] != "":
        key = (row["variety"], row["protection"])
        groups.setdefault(key, []).append(float(row["bird_damage_pct"]))
means = {key: sum(values) / len(values) for key, values in groups.items()}

for variety in "ABC":
    none = means[(variety, "none")]
    net = means[(variety, "net")]
    print(f"{variety}: none {none:.1f}%, net {net:.1f}%, difference {none - net:.1f}")
```

Output:

```text
A: none 31.2%, net 4.5%, difference 26.8
B: none 18.3%, net 3.0%, difference 15.3
C: none 40.5%, net 6.5%, difference 34.0
```

In this simulated data, variety C suffers most without nets, so it also gains most from them.

</details>

## Lesson 5: JSON files

<details><summary>Show answers</summary>

1. `None`.
2. `json.loads`.
3 and 4. Load, change, save:

```python
import json

crops = [
    {"crop": "maize", "price": 3.5},
    {"crop": "rice", "price": 7.0},
    {"crop": "sorghum", "price": 4.0},
]
with open("prices.json", "w", encoding="utf-8") as file:
    json.dump(crops, file)

with open("prices.json", encoding="utf-8") as file:
    crops = json.load(file)
print(max(crops, key=lambda item: item["price"])["crop"])

for item in crops:
    item["price"] = round(item["price"] * 1.05, 2)
with open("prices.json", "w", encoding="utf-8") as file:
    json.dump(crops, file)
print([item["price"] for item in crops])
```

Output:

```text
rice
[3.68, 7.35, 4.2]
```

The first price is really 3.675. Both 3.67 and 3.68 are reasonable, and Python's answer depends on how the number is stored.

5. A nested loop makes one row for each species at each site:

```python
import csv

sites = [
    {"site": "North", "birds": {"weaver": 12, "dove": 3}},
    {"site": "South", "birds": {"weaver": 5}},
]
with open("birds.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["site", "species", "count"])
    writer.writeheader()
    for site in sites:
        for species, count in site["birds"].items():
            writer.writerow({"site": site["site"], "species": species, "count": count})

with open("birds.csv", encoding="utf-8") as file:
    print(file.read())
```

Output:

```text
site,species,count
North,weaver,12
North,dove,3
South,weaver,5
```

</details>

## Lesson 6: Excel and a full workflow

<details><summary>Show answers</summary>

1. They are lost. Only the values are saved.
2. `utf-8-sig`.
3, 4 and 5. One function answers all of them:

```python
import csv
import statistics


def summarise_file(file_name, group_column, value_column):
    """Return the removed plots and the mean for each group."""
    with open(file_name, newline="", encoding="utf-8") as file:
        rows = list(csv.DictReader(file))
    groups = {}
    removed = []
    for row in rows:
        if row[value_column] == "":
            removed.append(row["plot"])
        else:
            groups.setdefault(row[group_column], []).append(float(row[value_column]))
    means = {name: round(statistics.mean(values), 2) for name, values in groups.items()}
    return removed, means


print(summarise_file("sorghum_trial.csv", "protection", "bird_damage_pct"))
print(summarise_file("sorghum_trial.csv", "block", "yield_t_ha"))
```

Output:

```text
(['15'], {'none': 31.09, 'net': 4.67})
(['22'], {'1': 3.58, '2': 3.65, '3': 3.52, '4': 3.58})
```

Plot 15 is removed for damage, and plot 22 for yield. The blocks have similar means, so no part of the field seems much better than another. Block 4 is missing one of its plots with a net, so compare it with care.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. It closes the file, even if an error happened.
2. Its contents are erased.
3. They still work when the project moves to another folder or computer.
4. Strings.
5. When the data is nested, when records differ, or for settings.

**Debugging.** The numbers are written without `\n`, so the file holds `123` on one line. And `line` is text, so it must be converted:

```python
with open("numbers.txt", "w", encoding="utf-8") as file:
    for n in [1, 2, 3]:
        file.write(f"{n}\n")

with open("numbers.txt", encoding="utf-8") as file:
    total = 0
    for line in file:
        total += int(line)
print(total)
```

Output:

```text
6
```

**Mini-project**

```python
import csv
import json
from pathlib import Path


def load_entries(path):
    """Return the saved entries, or an empty list."""
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def add_entry(path, plot, note):
    """Add one entry and save the diary."""
    entries = load_entries(path)
    entries.append({"plot": plot, "note": note})
    path.write_text(json.dumps(entries, indent=2), encoding="utf-8")


def search(path, word):
    """Return entries whose note contains the word, in any case."""
    return [entry for entry in load_entries(path) if word.lower() in entry["note"].lower()]


def export_csv(path, csv_path):
    """Write all entries to a CSV file."""
    with open(csv_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["plot", "note"])
        writer.writeheader()
        writer.writerows(load_entries(path))


path = Path("diary.json")
assert load_entries(path) == []
add_entry(path, 1, "Birds on panicles")
add_entry(path, 2, "Looks healthy")
assert len(load_entries(path)) == 2
assert search(path, "birds") == [{"plot": 1, "note": "Birds on panicles"}]
assert search(path, "rust") == []
export_csv(path, "diary.csv")
assert Path("diary.csv").read_text(encoding="utf-8").splitlines()[0] == "plot,note"
print("All tests passed")
```

Output:

```text
All tests passed
```

Every function goes through `load_entries`, so only one place needs to know how the diary is stored.

</details>

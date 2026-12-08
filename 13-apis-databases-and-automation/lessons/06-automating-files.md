# Lesson 6: Automating files and folders

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/06-automating-files.ipynb)

## Learning objectives

- Plan, check and run a batch job.
- Rename, sort and verify many files.
- Make it safe to run twice.

## Introduction

You return from the field with 3,000 photos called `IMG_4821.jpg`. A script can sort them by date and plot in seconds. It can also destroy them in seconds. This lesson is about the first outcome.

## The idea in plain English

Measure twice, cut once. First **list** what would happen, look at it, and only then do it.

## Why it matters

Good file habits protect data that can't be collected again.

## Five safety rules

1. Work on a **copy**, never on the only original.
2. Do a **dry run**.
3. Never **overwrite**.
4. Keep a **log** of every change.
5. **Verify** the result.

## A practice folder

```python
from pathlib import Path

inbox = Path("inbox")
inbox.mkdir(exist_ok=True)
for name in ["2026-06-14_plot3.jpg", "2026-06-14_plot12.jpg", "2026-07-02_plot3.jpg", "notes.txt", "selfie.jpg"]:
    (inbox / name).write_text(f"contents of {name}", encoding="utf-8")
print(len(list(inbox.iterdir())), "files")
```

Output:

```text
5 files
```

## Step 1: plan

```python continue
import re

PATTERN = re.compile(r"(\d{4}-\d{2})-\d{2}_plot(\d+)\.jpg")


def make_plan(source, target):
    """Return (from, to) pairs and the files that don't fit."""
    plan, skipped = [], []
    for path in sorted(source.iterdir()):
        match = PATTERN.fullmatch(path.name)
        if match:
            month, plot = match.groups()
            plan.append((path, target / month / f"plot_{int(plot):03d}_{path.name[:10]}.jpg"))
        else:
            skipped.append(path.name)
    return plan, skipped


plan, skipped = make_plan(inbox, Path("sorted"))
for old, new in plan:
    print(old.name, "->", new.as_posix())
print("skipped:", skipped)
```

Output:

```text
2026-06-14_plot12.jpg -> sorted/2026-06/plot_012_2026-06-14.jpg
2026-06-14_plot3.jpg -> sorted/2026-06/plot_003_2026-06-14.jpg
2026-07-02_plot3.jpg -> sorted/2026-07/plot_003_2026-07-02.jpg
skipped: ['notes.txt', 'selfie.jpg']
```

Nothing has been touched yet.

## Step 2: check

```python continue
targets = [new for _, new in plan]
assert len(targets) == len(set(targets)), "two files would get the same name"
assert not any(new.exists() for new in targets), "a target already exists"
print("plan is safe")
```

Output:

```text
plan is safe
```

## Step 3: copy, with a log

```python continue
import csv
import shutil


def run_plan(plan, log_path):
    """Copy each file and record it."""
    with open(log_path, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["from", "to"])
        for old, new in plan:
            new.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(old, new)
            writer.writerow([old.as_posix(), new.as_posix()])


run_plan(plan, "copy_log.csv")
print(sum(1 for path in Path("sorted").rglob("*.jpg")), "copied")
```

Output:

```text
3 copied
```

`copy2` keeps the file's date. We **copy** and don't move, so the originals are still in the inbox.

## Step 4: verify

```python continue
import hashlib


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


print(all(fingerprint(old) == fingerprint(new) for old, new in plan))
```

Output:

```text
True
```

Identical fingerprints mean identical files. Only after this check, and with a backup, should you think about clearing the memory card.

## More examples

### Find duplicate files

```python continue
(inbox / "selfie_copy.jpg").write_bytes((inbox / "selfie.jpg").read_bytes())
groups = {}
for path in sorted(inbox.iterdir()):
    groups.setdefault(fingerprint(path), []).append(path.name)
print([names for names in groups.values() if len(names) > 1])
```

Output:

```text
[['selfie.jpg', 'selfie_copy.jpg']]
```

The names differ, but the contents are the same. Report duplicates, and let a person decide.

### What's missing?

```python continue
photographed = {int(PATTERN.fullmatch(old.name)[2]) for old, _ in plan if old.name.startswith("2026-06")}
expected = {3, 5, 12}
print("no June photo of plot", sorted(expected - photographed))
```

Output:

```text
no June photo of plot [5]
```

### Only what's new

```python continue
def new_files(source, done_path):
    """Return files that haven't been processed, and remember them."""
    done_path = Path(done_path)
    done = set(done_path.read_text(encoding="utf-8").split("\n")) if done_path.exists() else set()
    fresh = [path.name for path in sorted(source.glob("*.jpg")) if path.name not in done]
    done_path.write_text("\n".join(sorted(done | set(fresh))), encoding="utf-8")
    return fresh


print(len(new_files(inbox, "done.txt")), len(new_files(inbox, "done.txt")))
```

Output:

```text
5 0
```

The second run finds nothing to do. A job that can safely run twice is called **idempotent**.

### Carry on after a failure

```python
def process_all(names, process):
    """Process everything, and collect the failures."""
    failures = {}
    for name in names:
        try:
            process(name)
        except Exception as error:
            failures[name] = f"{type(error).__name__}: {error}"
    return failures


print(process_all(["4", "x", "6"], float))
```

Output:

```text
{'x': "ValueError: could not convert string to float: 'x'"}
```

This is one of the few places where `except Exception` is right: at the top of a batch, and **with every failure recorded**.

### Make a ZIP backup

```python
import zipfile
from pathlib import Path

Path("data").mkdir(exist_ok=True)
for name in ["a.csv", "b.csv"]:
    Path("data", name).write_text("1,2\n", encoding="utf-8")

with zipfile.ZipFile("backup.zip", "w", zipfile.ZIP_DEFLATED) as archive:
    for path in sorted(Path("data").rglob("*.csv")):
        archive.write(path)

with zipfile.ZipFile("backup.zip") as archive:
    print(archive.namelist(), archive.testzip() is None)
```

Output:

```text
['data/a.csv', 'data/b.csv'] True
```

`testzip` returns `None` if nothing is damaged.

### Many files at the same time

```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=4) as pool:
    sizes = list(pool.map(len, ["a", "bb", "ccc"]))
print(sizes)
```

Output:

```text
[1, 2, 3]
```

Threads help when a program mostly **waits**, as with downloads. For heavy calculations, use `ProcessPoolExecutor` in a script.

> **Coming from R?** `fs::file_copy()` and `purrr::safely()` cover similar ground.

## Common mistakes

- Moving or deleting before verifying.
- Trusting file dates. Copying can change them, so put the date in the name.
- `IMG_1.jpg` from two phones: the second overwrites the first.

## Practical applications

Organising field photos, backing up data and converting whole folders of instrument files.

## Exercises

**Level 1**

1. What is a dry run?
2. What does "idempotent" mean?

**Level 2**

3. Write a script that reports the number and total size of files for each file ending in a folder.
4. Add an `undo` function that uses `copy_log.csv` to remove the copies, but only if their fingerprints still match the originals.

## Challenge

5. Write a complete photo importer for your own project. It needs a dry run, a log, duplicate detection and a report of plots without photos.

## Summary

Plan, check, copy, log, verify. Make jobs that can run twice, and never let a failure disappear.

## Further reading

- [shutil](https://docs.python.org/3/library/shutil.html)

[← Previous](05-web-scraping.md) | [Stage overview](../README.md) | [Next: Automating reports →](07-automating-reports.md)

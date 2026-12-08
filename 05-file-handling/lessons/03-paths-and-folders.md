# Lesson 3: Paths and folders

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/03-paths-and-folders.ipynb)

## Learning objectives

- Describe where a file is, using a path.
- Create folders and list files with `pathlib`.
- Move and rename files safely.

## Introduction

A project soon has folders for raw data, results and images. Your program needs a way to say which file it means, on any computer.

## The idea in plain English

A **path** is a file's address. An **absolute** path is the full address, such as `C:/Users/Ama/data/trial.csv`. A **relative** path gives directions from where you are, such as `data/trial.csv`.

`pathlib` is the standard-library module for paths. Its `Path` understands addresses and can answer questions about them.

## Why it matters

With relative paths, your project still works when you move it to another computer.

## Simple examples

### Build a path and take it apart

```python
from pathlib import Path

path = Path("data") / "2026" / "trial_A.csv"
print(path.as_posix())
print(path.name)
print(path.stem)
print(path.suffix)
print(path.parent.name)
```

Output:

```text
data/2026/trial_A.csv
trial_A.csv
trial_A
.csv
2026
```

**Line by line:** `/` joins the parts of a path, using the right separator for your computer. `.name` is the file name, `.stem` is the name without its ending, `.suffix` is the ending, and `.parent` is the folder. These have no brackets because they are stored facts, not actions. `.as_posix()` shows the path with `/` even on Windows.

### Does it exist?

```python
from pathlib import Path

print(Path("trial.csv").exists())
Path("trial.csv").write_text("A,4.2\n", encoding="utf-8")
print(Path("trial.csv").exists())
print(Path("trial.csv").read_text(encoding="utf-8"))
```

Output:

```text
False
True
A,4.2
```

`.write_text` and `.read_text` open, use and close a file in one step. They are handy for small files.

### Create folders

```python
from pathlib import Path

results = Path("results") / "week_1"
results.mkdir(parents=True, exist_ok=True)
print(results.is_dir())
```

Output:

```text
True
```

`parents=True` also creates `results` if needed. `exist_ok=True` means "no error if it's already there".

## More examples

The next cells use this practice folder:

```python
from pathlib import Path

folder = Path("field_photos")
folder.mkdir(exist_ok=True)
for name in ["leaf_2.jpg", "leaf_1.jpg", "notes.txt", "panicle_1.jpg"]:
    (folder / name).write_text("practice file", encoding="utf-8")
```

### List everything

```python continue
for path in sorted(folder.iterdir()):
    print(path.name)
```

Output:

```text
leaf_1.jpg
leaf_2.jpg
notes.txt
panicle_1.jpg
```

### List by pattern

```python continue
print([path.name for path in sorted(folder.glob("*.jpg"))])
print([path.name for path in sorted(folder.glob("leaf_*"))])
```

Output:

```text
['leaf_1.jpg', 'leaf_2.jpg', 'panicle_1.jpg']
['leaf_1.jpg', 'leaf_2.jpg']
```

In a pattern, `*` means "anything". We use `sorted` because the order isn't guaranteed.

### Count files by type

```python continue
counts = {}
for path in folder.iterdir():
    counts[path.suffix] = counts.get(path.suffix, 0) + 1
print(sorted(counts.items()))
```

Output:

```text
[('.jpg', 3), ('.txt', 1)]
```

### Search subfolders too

```python continue
(folder / "old").mkdir(exist_ok=True)
(folder / "old" / "leaf_0.jpg").write_text("practice file", encoding="utf-8")

print(len(list(folder.glob("*.jpg"))))
print(len(list(folder.rglob("*.jpg"))))
```

Output:

```text
3
4
```

The `r` in `rglob` stands for recursive: it looks inside every subfolder.

### Rename

```python continue
old_path = folder / "panicle_1.jpg"
new_path = folder / "panicle_001.jpg"
old_path.rename(new_path)
print(old_path.exists(), new_path.exists())
```

Output:

```text
False True
```

### Plan new names before changing anything

```python continue
for number, path in enumerate(sorted(folder.glob("leaf_*.jpg")), start=1):
    new_name = f"2026_leaf_{number:03d}{path.suffix}"
    print(f"{path.name} -> {new_name}")
```

Output:

```text
leaf_1.jpg -> 2026_leaf_001.jpg
leaf_2.jpg -> 2026_leaf_002.jpg
```

This only **prints** the plan. Check it, then add `path.rename(folder / new_name)`. This habit is called a **dry run**.

### Copy a file

```python continue
import shutil

backup = Path("backup")
backup.mkdir(exist_ok=True)
shutil.copy(folder / "notes.txt", backup)
print((backup / "notes.txt").exists())
```

Output:

```text
True
```

> **Coming from R?** `folder / name` is like `file.path(folder, name)`, and `.glob("*.jpg")` is like `list.files(pattern = "\\.jpg$")`.

## Common mistakes

- **Backslashes.** `"C:\new"` contains a hidden new line. Use `"C:/new"` or `Path`.
- **Absolute paths in shared code.** `C:/Users/Ama/...` exists only on Ama's computer.
- **Renaming onto an existing file.** On macOS, Linux and Colab, this silently replaces it. Check `.exists()` first.
- **Deleting by program.** `path.unlink()` deletes a file for good, with no recycle bin. Practise on copies.

## Practical applications

Processing every photo in a folder, making a results folder for each run, and giving 500 images tidy names.

## Exercises

**Level 1**

1. For `Path("images/leaf_01.png")`, what are `.stem` and `.suffix`?
2. What is the difference between `glob` and `rglob`?

**Level 2**

3. Create a folder `samples` containing `S1.txt` to `S5.txt`, using a loop.
4. Print the names of the files in `samples` whose number is above 3.

## Challenge

5. Write `next_free_name(folder, stem, suffix)`. It returns the first path that doesn't exist yet: `result.csv`, then `result_2.csv`, `result_3.csv` and so on.

## Summary

Build paths with `Path` and `/`. Use `.glob()` to find files. Do a dry run before you rename or move anything.

## Further reading

- [pathlib](https://docs.python.org/3/library/pathlib.html)

[← Previous](02-reading-files.md) | [Stage overview](../README.md) | [Next: CSV files →](04-csv-files.md)

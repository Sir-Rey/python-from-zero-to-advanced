# Project 9: File organiser

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/15-capstone-projects/09-file-organiser.ipynb)

## Problem statement

A folder contains hundreds of photos, spreadsheets and documents. Build a tool that sorts them into subfolders by type, **without ever losing a file**.

## Learning objectives

- Work with many files safely.
- Separate planning from doing.
- Handle name clashes.

## Required concepts

`pathlib` (Stage 05), functions (Stage 04), defensive code (Stage 06).

## Requirements

1. `category(path)` returns `"images"`, `"data"`, `"documents"` or `"other"`, ignoring capitals in the file ending.
2. `make_plan(folder)` returns a list of `(old_path, new_path)` for the files directly in the folder. It moves nothing.
3. Two files must never end up with the same new path. Add `_2`, `_3` and so on if a name is taken.
4. `organise(folder, dry_run=True)` prints the plan, and moves files only when `dry_run=False`.

## Step-by-step guidance

1. Put the file endings in a dictionary, such as `{"images": {".jpg", ".png"}}`.
2. Write `make_plan` with `folder.iterdir()` and `.is_file()`. Use `sorted`, so that the order is predictable.
3. For clashes, check both the files that exist and the paths already in your plan.
4. Write `organise`. Create each subfolder just before you use it.

**Use only a practice folder until every test passes.** This makes one:

```python exercise
from pathlib import Path

practice = Path("practice")
practice.mkdir(exist_ok=True)
for name in ["leaf.JPG", "trial.csv", "notes.txt", "mystery.xyz"]:
    (practice / name).write_text(name, encoding="utf-8")
```

## Expected output

```text
leaf.JPG -> images/leaf.JPG
mystery.xyz -> other/mystery.xyz
notes.txt -> documents/notes.txt
trial.csv -> data/trial.csv
Dry run: nothing was moved
```

## Your program

```python exercise
from pathlib import Path

CATEGORIES = {
    "images": {".jpg", ".jpeg", ".png", ".tif"},
    "data": {".csv", ".xlsx", ".json"},
    "documents": {".txt", ".pdf", ".docx", ".md"},
}


def category(path):
    """Return the name of the subfolder for a file."""
    # Replace this line with your code
    return None
```

## Testing

```python exercise
import tempfile

assert category(Path("leaf.JPG")) == "images"
assert category(Path("data.xyz")) == "other"

with tempfile.TemporaryDirectory() as temporary:
    folder = Path(temporary)
    for name in ["leaf.jpg", "trial.csv"]:
        (folder / name).write_text("new", encoding="utf-8")
    (folder / "images").mkdir()
    (folder / "images" / "leaf.jpg").write_text("old", encoding="utf-8")

    organise(folder)
    assert (folder / "leaf.jpg").exists()

    organise(folder, dry_run=False)
    assert not (folder / "leaf.jpg").exists()
    assert (folder / "images" / "leaf.jpg").read_text(encoding="utf-8") == "old"
    assert (folder / "images" / "leaf_2.jpg").read_text(encoding="utf-8") == "new"
    assert (folder / "data" / "trial.csv").exists()
print("All tests passed")
```

`tempfile` makes a temporary folder that is deleted afterwards, which is perfect for testing.

## Extension challenges

- Save the list of moves to a CSV file, and write `undo(log_path)`.
- Organise photos by the month in their names, such as `2026-06-14_plot3.jpg`.
- Find files with identical contents, and **report** them without deleting anything.

[← Previous project](08-student-records.md) | [All projects](../README.md) | [Next project →](10-dataset-explorer.md)

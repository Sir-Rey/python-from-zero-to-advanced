# Stage 05 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What does `with` do when its block ends?
2. What happens to an existing file opened with `"w"`?
3. Why use relative paths in a project?
4. What type are the values from `csv.DictReader`?
5. When is JSON a better choice than CSV?

## Debugging

This should print the total of the numbers in the file. It has two mistakes.

```python exercise
with open("numbers.txt", "w", encoding="utf-8") as file:
    for n in [1, 2, 3]:
        file.write(str(n))

with open("numbers.txt", encoding="utf-8") as file:
    total = 0
    for line in file:
        total += line
print(total)
```

## Mini-project: a field diary

**Problem.** You want to record field observations that are still there tomorrow.

**Requirements**

1. `load_entries(path)` returns a list from a JSON file, or an empty list if the file doesn't exist.
2. `add_entry(path, plot, note)` adds `{"plot": ..., "note": ...}` and saves the file.
3. `search(path, word)` returns the entries whose note contains the word, ignoring capital letters.
4. `export_csv(path, csv_path)` writes all entries to a CSV file.

**Test it**

```python exercise
from pathlib import Path

path = Path("diary.json")
path.unlink(missing_ok=True)  # start fresh: deletes diary.json if it exists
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

**Extension.** Add the date to each entry. `from datetime import date` and `str(date.today())` will help.

**Ready to move on?** Continue to [Stage 06](../06-error-handling/README.md) once your diary passes its tests. See the [solutions](../solutions/05-file-handling.md) when you have tried it.

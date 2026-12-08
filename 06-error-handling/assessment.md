# Stage 06 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. Which kind of error gives a wrong answer without a message?
2. In a long traceback, what do you read first, and where might the real cause be?
3. Why should you name the exception in `except`?
4. When does `finally` run?
5. What is the difference between `raise` and `return None`?

## Debugging

This should print `Valid: [4.2, 5.0]` and `Skipped: 1`. It has three mistakes.

```python exercise
values = ["4.2", "n/a", "5.0"]
valid = []
skipped = 0
for value in values:
    try:
        valid.append(value)
    except TypeError:
        skipped = 1
print(f"Valid: {vaild}")
print(f"Skipped: {skipped}")
```

## Mini-project: a data quality checker

**Problem.** Before anyone analyses a data file, you want a report of everything that's wrong with it.

**Requirements**

1. `check_value(text, low, high)` returns `None` if the value is fine. Otherwise it returns `"missing"`, `"not a number"` or `"out of range"`.
2. `check_rows(rows, limits)` returns a list of `(row_number, column, problem)`, counting rows from 1. `limits` is a dictionary such as `{"height_cm": (1, 400)}`.
3. If a column isn't in the data at all, `check_rows` raises a `ValueError` that names it.

**Test it**

```python exercise
limits = {"height_cm": (1, 400), "damage_pct": (0, 100)}
rows = [
    {"height_cm": "150", "damage_pct": "12"},
    {"height_cm": "", "damage_pct": "120"},
    {"height_cm": "tall", "damage_pct": "0"},
]
assert check_value("150", 1, 400) is None
assert check_value(" ", 1, 400) == "missing"
assert check_rows(rows, limits) == [
    (2, "height_cm", "missing"),
    (2, "damage_pct", "out of range"),
    (3, "height_cm", "not a number"),
]
try:
    check_rows([{"height": "150"}], limits)
    print("Should have failed")
except ValueError as error:
    assert "height_cm" in str(error)
    print("All tests passed")
```

**Extension.** Run it on `sorghum_trial.csv`, and save the report as a CSV file.

**Ready to move on?** Continue to [Stage 07](../07-object-oriented-programming/README.md) once your checker passes its tests. See the [solutions](../solutions/06-error-handling.md) when you have tried it.

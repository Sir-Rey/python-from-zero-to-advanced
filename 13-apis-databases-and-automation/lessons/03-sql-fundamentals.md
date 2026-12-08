# Lesson 3: SQL fundamentals

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/03-sql-fundamentals.ipynb)

## Learning objectives

- Explain what a database is.
- Select, filter, sort and group with SQL.
- Join tables.

## Introduction

Three people edit `trial_final_v7.xlsx` at the same time. Disaster. A **database** keeps data in one place, checks it, and answers questions about it.

## The idea in plain English

A database is a set of linked tables with a strict librarian. You don't search the shelves yourself. You hand over a question written in **SQL** (Structured Query Language), and get the answer.

**SQLite** is a complete database in a single file. It comes with Python, so there's nothing to install.

## Why it matters

SQL has been the standard for decades, and almost every organisation uses it.

## Set up

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript(
    """
    CREATE TABLE plots (plot INTEGER PRIMARY KEY, variety TEXT NOT NULL, block INTEGER);
    CREATE TABLE harvest (plot INTEGER, kg REAL);
    INSERT INTO plots VALUES (1, 'A', 1), (2, 'B', 1), (3, 'A', 2), (4, 'C', 2);
    INSERT INTO harvest VALUES (1, 6.3), (2, 5.1), (3, 6.9);
    """
)


def ask(question):
    """Run a query and print the rows."""
    for row in db.execute(question):
        print(row)


ask("SELECT * FROM plots")
```

Output:

```text
(1, 'A', 1)
(2, 'B', 1)
(3, 'A', 2)
(4, 'C', 2)
```

`:memory:` makes a temporary database. With a name such as `"trial.db"`, it becomes a file. `PRIMARY KEY` means that every plot number is unique. `*` means "all columns".

## Asking questions

### Choose columns and filter

```python continue
ask("SELECT plot, variety FROM plots WHERE block = 1")
```

Output:

```text
(1, 'A')
(2, 'B')
```

SQL uses a single `=` to compare.

### Two conditions

```python continue
ask("SELECT plot FROM plots WHERE block = 2 AND variety IN ('A', 'B')")
```

Output:

```text
(3,)
```

### Sort and limit

```python continue
ask("SELECT plot, kg FROM harvest ORDER BY kg DESC LIMIT 2")
```

Output:

```text
(3, 6.9)
(1, 6.3)
```

### Count and average

```python continue
ask("SELECT COUNT(*), ROUND(AVG(kg), 2), MAX(kg) FROM harvest")
```

Output:

```text
(3, 6.1, 6.9)
```

### Group

```python continue
ask("SELECT variety, COUNT(*) AS plots FROM plots GROUP BY variety ORDER BY variety")
```

Output:

```text
('A', 2)
('B', 1)
('C', 1)
```

`AS` gives a column a name.

### Filter groups

```python continue
ask("SELECT variety, COUNT(*) FROM plots GROUP BY variety HAVING COUNT(*) > 1")
```

Output:

```text
('A', 2)
```

`WHERE` filters rows **before** grouping, and `HAVING` filters groups **afterwards**.

## Joining tables

```python continue
ask(
    """
    SELECT plots.plot, variety, kg
    FROM plots
    JOIN harvest ON harvest.plot = plots.plot
    """
)
```

Output:

```text
(1, 'A', 6.3)
(2, 'B', 5.1)
(3, 'A', 6.9)
```

Plot 4 has no harvest, so it's missing. A `LEFT JOIN` keeps it:

```python continue
ask("SELECT p.plot, p.variety, h.kg FROM plots p LEFT JOIN harvest h ON h.plot = p.plot")
```

Output:

```text
(1, 'A', 6.3)
(2, 'B', 5.1)
(3, 'A', 6.9)
(4, 'C', None)
```

`p` and `h` are short names. SQL's `NULL` becomes `None`.

### What hasn't been harvested?

```python continue
ask("SELECT p.plot FROM plots p LEFT JOIN harvest h ON h.plot = p.plot WHERE h.kg IS NULL")
```

Output:

```text
(4,)
```

### Everything together

```python continue
ask(
    """
    SELECT variety, COUNT(kg) AS n, ROUND(AVG(kg), 2) AS mean_kg
    FROM plots JOIN harvest USING (plot)
    GROUP BY variety
    ORDER BY mean_kg DESC
    """
)
```

Output:

```text
('A', 2, 6.6)
('B', 1, 5.1)
```

The order of writing is always: SELECT, FROM, JOIN, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT.

## Changing data

```python continue
db.execute("UPDATE harvest SET kg = 5.4 WHERE plot = 2")
db.execute("DELETE FROM harvest WHERE plot = 3")
ask("SELECT * FROM harvest")
```

Output:

```text
(1, 6.3)
(2, 5.4)
```

**Danger:** an `UPDATE` or `DELETE` without `WHERE` changes **every** row. Run a `SELECT` with the same `WHERE` first.

### Rules protect your data

```python error continue
db.execute("INSERT INTO plots VALUES (1, 'B', 3)")
```

Output:

```text
sqlite3.IntegrityError: UNIQUE constraint failed: plots.plot
```

### Calculate and classify

```python continue
ask("SELECT plot, ROUND(kg * 10 / 15, 1) AS t_ha, CASE WHEN kg > 6 THEN 'high' ELSE 'low' END FROM harvest")
```

Output:

```text
(1, 4.2, 'high')
(2, 3.6, 'low')
```

For a 15 m² plot, kg x 10 / 15 gives tonnes per hectare.

## SQL and pandas

| SQL | pandas |
|---|---|
| `SELECT a, b` | `d[["a", "b"]]` |
| `WHERE x > 5` | `d[d["x"] > 5]` |
| `GROUP BY g` | `d.groupby("g")` |
| `ORDER BY x DESC` | `d.sort_values("x", ascending=False)` |
| `LEFT JOIN` | `d.merge(e, how="left")` |

> **Coming from R?** `dbplyr` writes SQL for you from dplyr code.

## Common mistakes

- `= NULL` never matches. Use `IS NULL`.
- Double quotation marks around text. SQL text uses single ones.
- Forgetting the `ON` condition, which pairs every row with every other row.

## Practical applications

A seed bank, a germplasm collection, or several seasons of trials.

## Exercises

**Level 1**

1. What is the difference between `WHERE` and `HAVING`?
2. What does `LEFT JOIN` keep that `JOIN` drops?

**Level 2** (use the tables above)

3. List the plots of variety A, highest plot number first.
4. Give the total kg for each block.

## Challenge

5. Design three linked tables for a trial that is repeated over several seasons: seasons, plots and measurements. Write a query for the mean yield of each variety in each season.

## Summary

SELECT what, FROM where, WHERE which rows, GROUP BY which groups, ORDER BY which order. Join tables on a shared key.

## Further reading

- [SQLBolt](https://sqlbolt.com/) (interactive lessons)
- [SQLite: SQL as understood by SQLite](https://www.sqlite.org/lang.html)

[← Previous](02-working-with-apis.md) | [Stage overview](../README.md) | [Next: Python and databases →](04-python-and-databases.md)

# Lesson 4: Python and databases

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/04-python-and-databases.ipynb)

## Learning objectives

- Store data safely from Python.
- Use transactions.
- Move data between pandas and SQLite.

## Introduction

You can ask questions in SQL. Now let's build a small research database with Python, the safe way.

## The idea in plain English

A **transaction** is like a bank transfer: the money leaves one account **and** arrives in the other, or nothing happens at all. It never stops halfway.

## Why it matters

A power cut in the middle of saving 500 records shouldn't leave you with 273 of them.

## Create a database file

```python
import sqlite3
from contextlib import closing

with closing(sqlite3.connect("field.db")) as db, db:
    db.execute("DROP TABLE IF EXISTS samples")
    db.execute(
        """
        CREATE TABLE samples (
            id INTEGER PRIMARY KEY,
            site TEXT NOT NULL,
            ph REAL CHECK (ph BETWEEN 0 AND 14)
        )
        """
    )
print("created")
```

Output:

```text
created
```

Two things happen in the `with` line. `closing` closes the connection at the end. The second `db` is the transaction: it saves (**commits**) if all goes well, and undoes everything (**rolls back**) after an error.

## Insert safely

```python continue
def add_samples(rows):
    """Save all rows, or none."""
    with closing(sqlite3.connect("field.db")) as db, db:
        db.executemany("INSERT INTO samples (site, ph) VALUES (?, ?)", rows)


def count():
    with closing(sqlite3.connect("field.db")) as db:
        return db.execute("SELECT COUNT(*) FROM samples").fetchone()[0]


add_samples([("North", 6.4), ("South", 5.1)])
print(count())
```

Output:

```text
2
```

The `?` marks are **placeholders**. SQLite fills in the values safely.

### All or nothing

```python continue
try:
    add_samples([("East", 7.0), ("West", 70)])
except sqlite3.IntegrityError as error:
    print("Refused:", error)
print(count())
```

Output:

```text
Refused: CHECK constraint failed: ph BETWEEN 0 AND 14
2
```

The second row breaks the pH rule, so the first one isn't saved either.

## SQL injection

Never build SQL with an f-string. Watch what a nasty input can do:

```python continue
typed = "x' OR '1'='1"
with closing(sqlite3.connect("field.db")) as db:
    unsafe = db.execute(f"SELECT COUNT(*) FROM samples WHERE site = '{typed}'").fetchone()
    safe = db.execute("SELECT COUNT(*) FROM samples WHERE site = ?", (typed,)).fetchone()
print("unsafe:", unsafe[0], "safe:", safe[0])
```

Output:

```text
unsafe: 2 safe: 0
```

The unsafe version returned **all** rows, because the input changed the question itself. This attack is called **SQL injection**. Always use `?`. Even an innocent name like `N'Djamena` would break the f-string version.

## Read rows by name

```python continue
with closing(sqlite3.connect("field.db")) as db:
    db.row_factory = sqlite3.Row
    for row in db.execute("SELECT * FROM samples ORDER BY ph"):
        print(row["site"], row["ph"])
```

Output:

```text
South 5.1
North 6.4
```

## With pandas

```python download
from urllib.request import urlretrieve

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
urlretrieve(url, "sorghum_trial.csv")
```

### CSV to database

```python
import sqlite3
from contextlib import closing

import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
with closing(sqlite3.connect("trial.db")) as db:
    print(trial.to_sql("trial", db, if_exists="replace", index=False), "rows saved")
```

Output:

```text
24 rows saved
```

### Query to DataFrame

```python continue
question = """
    SELECT variety, protection, ROUND(AVG(yield_t_ha), 2) AS mean_yield
    FROM trial
    GROUP BY variety, protection
"""
with closing(sqlite3.connect("trial.db")) as db:
    means = pd.read_sql(question, db)
print(means.pivot(index="variety", columns="protection", values="mean_yield"))
```

Output:

```text
protection   net  none
variety
A           4.15  2.92
B           4.00  3.35
C           4.55  2.63
```

### With a parameter

```python continue
with closing(sqlite3.connect("trial.db")) as db:
    heavy = pd.read_sql("SELECT plot FROM trial WHERE bird_damage_pct > ?", db, params=(40,))
print(heavy["plot"].tolist())
```

Output:

```text
[5, 17]
```

Let the database pick the rows, then analyse them in pandas. This works even when the whole table is too big for memory.

## Linked tables

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.execute("PRAGMA foreign_keys = ON")
db.executescript(
    """
    CREATE TABLE farms (id INTEGER PRIMARY KEY, name TEXT UNIQUE);
    CREATE TABLE visits (
        farm_id INTEGER NOT NULL REFERENCES farms (id),
        day TEXT NOT NULL,
        damage REAL,
        UNIQUE (farm_id, day)
    );
    INSERT INTO farms (name) VALUES ('Abena'), ('Musa');
    INSERT INTO visits VALUES (1, '2026-08-01', 12), (1, '2026-08-08', 20), (2, '2026-08-01', 5);
    """
)
print(db.execute("SELECT name, MAX(damage) FROM farms JOIN visits ON farm_id = id GROUP BY name").fetchall())
```

Output:

```text
[('Abena', 20.0), ('Musa', 5.0)]
```

Each farm's name is stored **once**. Correct it in one place, and it's right everywhere.

### A visit to a farm that doesn't exist

```python error continue
db.execute("INSERT INTO visits VALUES (99, '2026-08-01', 5)")
```

Output:

```text
sqlite3.IntegrityError: FOREIGN KEY constraint failed
```

`REFERENCES` makes a **foreign key**, which must point to a real farm. SQLite checks this only after `PRAGMA foreign_keys = ON`.

### Insert or update

```python continue
db.execute(
    """
    INSERT INTO visits VALUES (1, '2026-08-08', 22)
    ON CONFLICT (farm_id, day) DO UPDATE SET damage = excluded.damage
    """
)
print(db.execute("SELECT damage FROM visits WHERE day = '2026-08-08'").fetchall())
```

Output:

```text
[(22.0,)]
```

This is called an **upsert**. You can run the same import twice without creating duplicates.

### Faster searches

```python continue
db.execute("CREATE INDEX visits_by_day ON visits (day)")
plan = db.execute("EXPLAIN QUERY PLAN SELECT * FROM visits WHERE day = '2026-08-01'").fetchall()
print("visits_by_day" in str(plan))
db.close()
```

Output:

```text
True
```

An **index** works like the index of a book. It helps with large tables that you often search by that column.

## File, database or server?

| Situation | Use |
|---|---|
| One small table | CSV |
| Linked tables, or a single user | SQLite |
| Many people writing at once | PostgreSQL or MySQL |

> **Coming from R?** The `DBI` and `RSQLite` packages work the same way, with `params = list(...)`.

## Common mistakes

- f-strings in SQL.
- Forgetting to commit. Without the transaction in `with`, changes can be lost.
- Putting a database with personal data on GitHub.
- No backups. With SQLite, copy the file while nobody is writing.

## Practical applications

A field app that stores observations, or a lab's sample register.

## Exercises

**Level 1**

1. Why use `?` in a query?
2. What is a transaction?

**Level 2**

3. Create a table of seed lots with a rule that germination must be between 0 and 100. Show that a bad row is refused.
4. Load the sorghum trial into SQLite, and use SQL to find the best plot of each variety.

## Challenge

5. Write a class `FieldDatabase` with `add_farm`, `add_visit` (an upsert) and `summary`, which returns a DataFrame. Test it with a temporary file.

## Summary

Use placeholders, transactions and constraints. Let SQL select and pandas analyse.

## Further reading

- [sqlite3](https://docs.python.org/3/library/sqlite3.html)

[← Previous](03-sql-fundamentals.md) | [Stage overview](../README.md) | [Next: Web scraping →](05-web-scraping.md)

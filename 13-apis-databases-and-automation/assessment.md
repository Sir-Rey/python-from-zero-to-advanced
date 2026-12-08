# Stage 13 assessment

Work in a VS Code file or a [new Colab notebook](https://colab.research.google.com/#create=true).

## Review questions

1. What is the difference between GET and POST?
2. A server answers 429. What should your program do?
3. Why must you never put user input into SQL with an f-string?
4. Name two things to check before you scrape a website.
5. What makes a job safe to run twice?
6. How would you notice that a scheduled script stopped working a week ago?

## Debugging

This function has three serious problems. Find them.

```python exercise
def save_reading(db, site):
    response = requests.get(f"https://api.example.com/{site}")
    value = response.json()["rain"]
    db.execute(f"INSERT INTO rain VALUES ('{site}', {value})")
```

## Mini-project: a rain database

**Problem.** Collect daily rain for several sites in a database, so that the program can run every day, catch up after a break, and report totals.

**Requirements**

1. `create(db)` makes a table `rain` with `site`, `day` and `mm`. Each site and day can appear only once, and `mm` can't be negative.
2. `missing(db, site, start, end)` returns the days (as text) that aren't stored yet.
3. `update(db, sites, start, end, fetch)` gets the missing days with `fetch(site, day)` and stores them. One failing day must not stop the others. It returns the number saved and a list of failures.
4. `totals(db)` returns a dictionary with the total rain for each site.

**Test it**

```python exercise
import sqlite3
from datetime import date


def fake_fetch(site, day):
    if site == "S" and day == "2026-06-02":
        raise ConnectionError("no signal")
    return 10 if site == "N" else 5


db = sqlite3.connect(":memory:")
create(db)
start, end = date(2026, 6, 1), date(2026, 6, 3)
assert missing(db, "N", start, end) == ["2026-06-01", "2026-06-02", "2026-06-03"]
saved, failures = update(db, ["N", "S"], start, end, fake_fetch)
assert saved == 5
assert len(failures) == 1
assert totals(db) == {"N": 30, "S": 10}
saved, failures = update(db, ["N", "S"], start, end, lambda site, day: 1)
assert saved == 1
assert totals(db) == {"N": 30, "S": 11}
print("All tests passed")
```

**Extension.** Write a real `fetch` for Open-Meteo, and schedule the program.

**Ready to move on?** Continue to [Stage 14](../14-machine-learning-and-computer-vision/README.md). See the [solutions](../solutions/13-apis-databases-and-automation.md) when you have tried it.

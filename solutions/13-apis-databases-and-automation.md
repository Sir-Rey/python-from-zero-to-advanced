# Solutions: Stage 13

Try each exercise before you open its answer. There is often more than one good solution.

## Lesson 1: How the web works

<details><summary>Show answers</summary>

1. GET asks, and POST adds.
2. There's a problem with your request.
3. Send two POST requests, then `[plot["variety"] for plot in requests.get(f"{URL}/plots", timeout=5).json()]`.
4. The path is `/v2/soil`, and the query is `ph=6&site=N`.
5. Inside the class:

```python exercise
    def do_DELETE(self):
        name = self.path.strip("/").split("/")[-1]
        if PLOTS.pop(name, None) is None:
            self.reply(404, {"error": "not found"})
        else:
            self.reply(200, {"deleted": name})
```

</details>

## Lesson 2: Working with APIs

<details><summary>Show answers</summary>

1. The server may be overloaded. Growing pauses give it time to recover.
2. In an environment variable or a secrets tool, never in the code.
3. Call the API twice with different coordinates, and compare the sums.
4. Use a `for` loop with a limit:

```python
def fetch_all(fetch, max_pages=100):
    for page in range(1, max_pages + 1):
        answer = fetch(page)
        yield from answer["results"]
        if not answer["has_more"]:
            return


print(list(fetch_all(lambda page: {"results": [page], "has_more": True}, max_pages=3)))
```

Output:

```text
[1, 2, 3]
```

5. Combine `collect`, `RateLimiter` and the session with retries from the lesson.

</details>

## Lesson 3: SQL fundamentals

<details><summary>Show answers</summary>

1. `WHERE` filters rows before grouping, and `HAVING` filters groups afterwards.
2. Rows of the first table that have no match.
3. `SELECT plot FROM plots WHERE variety = 'A' ORDER BY plot DESC`
4. `SELECT block, SUM(kg) FROM plots JOIN harvest USING (plot) GROUP BY block`
5. Each measurement points to a plot, and each plot to a season:

```python
import sqlite3

db = sqlite3.connect(":memory:")
db.executescript(
    """
    CREATE TABLE seasons (id INTEGER PRIMARY KEY, year INTEGER);
    CREATE TABLE plots (id INTEGER PRIMARY KEY, season_id INTEGER REFERENCES seasons (id), variety TEXT);
    CREATE TABLE measurements (plot_id INTEGER REFERENCES plots (id), yield_t_ha REAL);
    INSERT INTO seasons VALUES (1, 2025), (2, 2026);
    INSERT INTO plots VALUES (1, 1, 'A'), (2, 1, 'B'), (3, 2, 'A'), (4, 2, 'A');
    INSERT INTO measurements VALUES (1, 4.0), (2, 3.5), (3, 4.2), (4, 4.4);
    """
)
question = """
    SELECT year, variety, ROUND(AVG(yield_t_ha), 2)
    FROM measurements
    JOIN plots ON plots.id = plot_id
    JOIN seasons ON seasons.id = season_id
    GROUP BY year, variety
    ORDER BY year, variety
"""
print(db.execute(question).fetchall())
```

Output:

```text
[(2025, 'A', 4.0), (2025, 'B', 3.5), (2026, 'A', 4.3)]
```

</details>

## Lesson 4: Python and databases

<details><summary>Show answers</summary>

1. It keeps the values separate from the command, so they can't change its meaning.
2. A group of changes that happen completely or not at all.
3. Use `germination REAL CHECK (germination BETWEEN 0 AND 100)`. A bad row raises an `IntegrityError`.
4. SQLite lets you take other columns from the row with the maximum:

```python
import sqlite3

import pandas as pd

db = sqlite3.connect(":memory:")
pd.read_csv("sorghum_trial.csv").to_sql("trial", db, index=False)
print(db.execute("SELECT variety, plot, MAX(yield_t_ha) FROM trial GROUP BY variety").fetchall())
```

Output:

```text
[('A', 8, 4.3), ('B', 16, 4.1), ('C', 24, 4.7)]
```

This shortcut is special to SQLite. Other databases need a window function.

5. Keep one connection in the class, and give it a `close` method or make it a context manager.

</details>

## Lesson 5: Web scraping

<details><summary>Show answers</summary>

1. For example: whether there's an API, the terms of use, robots.txt and whether it contains personal data.
2. Every `li` tag with the class `crop`.
3. `{item["data-code"]: float(item.b.text) for item in soup.select("li.crop")}`
4. `table.loc[table["Bags"].idxmax(), "Market"]` gives Techiman.
5. The pages are `catalogue/page-1.html` and so on. Titles are in `h3 a["title"]`, and prices in `.price_color`.

</details>

## Lesson 6: Automating files

<details><summary>Show answers</summary>

1. Showing what would happen, without doing it.
2. Running it again changes nothing more.
3. Add up `path.stat().st_size` for each suffix:

```python
from pathlib import Path

Path("demo").mkdir(exist_ok=True)
for name, text in {"a.txt": "123", "b.txt": "12", "c.csv": "1"}.items():
    Path("demo", name).write_text(text, encoding="utf-8")

totals = {}
for path in Path("demo").rglob("*"):
    if path.is_file():
        number, size = totals.get(path.suffix, (0, 0))
        totals[path.suffix] = (number + 1, size + path.stat().st_size)
print(sorted(totals.items()))
```

Output:

```text
[('.csv', (1, 1)), ('.txt', (2, 5))]
```

4. For each row in the log, compare the two fingerprints, then call `unlink` on the copy. If the original is missing, do nothing.
5. Project 13 in Stage 15 has a similar structure.

</details>

## Lesson 7: Automating reports

<details><summary>Show answers</summary>

1. So that each report is kept, and you can see when it was made.
2. It turns `&`, `<` and `>` into codes that a web page shows as normal text.
3 and 4. Loop over the groups inside one writer:

```python
import pandas as pd

trial = pd.read_csv("sorghum_trial.csv")
with pd.ExcelWriter("varieties.xlsx") as writer:
    for variety, rows in trial.groupby("variety"):
        rows.to_excel(writer, sheet_name=f"Variety {variety}", index=False)
print(pd.ExcelFile("varieties.xlsx").sheet_names)
print(trial.loc[trial["bird_damage_pct"] > 40].to_html(index=False).count("<tr") - 1, "plots in the table")
```

Output:

```text
['Variety A', 'Variety B', 'Variety C']
2 plots in the table
```

5. Start with `if data.empty: raise ValueError("no data")`, then reuse `build_page`.

</details>

## Lesson 8: Scheduling

<details><summary>Show answers</summary>

1. The program finished without a problem.
2. Every Monday at 07:00.
3. If nothing appears, check the paths first, then the scheduler's own history.
4. Use `end = min(end, date.today())` at the start.
5. Combine `missing_days` with the mini-project below.

</details>

## Assessment

<details><summary>Show answers</summary>

**Review**

1. GET reads data. POST sends new data.
2. Slow down: wait, then try again with longer pauses.
3. The input could change the meaning of the command (SQL injection).
4. For example, robots.txt and the terms of use.
5. It checks what has already been done, and doesn't duplicate it.
6. By checking the age of the newest record.

**Debugging.** There's no `timeout` and no check of the status. The answer isn't validated. And the SQL is built with an f-string, so it needs `?` placeholders. (It also never commits.)

**Mini-project**

```python
import sqlite3
from datetime import date, timedelta


def create(db):
    """Create the table for daily rain."""
    db.execute(
        "CREATE TABLE IF NOT EXISTS rain "
        "(site TEXT, day TEXT, mm REAL NOT NULL CHECK (mm >= 0), PRIMARY KEY (site, day))"
    )


def missing(db, site, start, end):
    """Return the days that aren't stored yet."""
    stored = {row[0] for row in db.execute("SELECT day FROM rain WHERE site = ?", (site,))}
    days = [str(start + timedelta(days=n)) for n in range((end - start).days + 1)]
    return [day for day in days if day not in stored]


def update(db, sites, start, end, fetch):
    """Fetch and store the missing days."""
    saved, failures = 0, []
    for site in sites:
        for day in missing(db, site, start, end):
            try:
                with db:
                    db.execute("INSERT INTO rain VALUES (?, ?, ?)", (site, day, fetch(site, day)))
                saved += 1
            except (ConnectionError, sqlite3.IntegrityError) as error:
                failures.append(f"{site} {day}: {error}")
    return saved, failures


def totals(db):
    """Return the total rain for each site."""
    return dict(db.execute("SELECT site, SUM(mm) FROM rain GROUP BY site"))


db = sqlite3.connect(":memory:")
create(db)
print(update(db, ["N"], date(2026, 6, 1), date(2026, 6, 3), lambda site, day: 4))
print(update(db, ["N"], date(2026, 6, 1), date(2026, 6, 4), lambda site, day: -1))
print(totals(db))
```

Output:

```text
(3, [])
(0, ['N 2026-06-04: CHECK constraint failed: mm >= 0'])
{'N': 12.0}
```

A failed day simply stays "missing", so the next run tries it again. The database itself refuses impossible values.

</details>

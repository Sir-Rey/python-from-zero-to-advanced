# Lesson 5: JSON files

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/05-file-handling/05-json-files.ipynb)

## Learning objectives

- Save lists and dictionaries to a JSON file and load them back.
- Choose between CSV and JSON.

## Introduction

A CSV is a flat table. What if one sample has three readings and another has ten? **JSON** can store nested data. It is also how most websites and apps exchange information.

## The idea in plain English

JSON is text that looks almost exactly like Python lists and dictionaries. Saving is like flat-packing furniture so it can travel. Loading puts it back together.

## Why it matters

You need JSON for web data (Stage 13), and it is ideal for saving the settings of an analysis. Image annotation tools often use it too.

## Simple examples

### Save and load

```python
import json

sample = {"id": "S1", "readings": [6.4, 6.6], "checked": True}

with open("sample.json", "w", encoding="utf-8") as file:
    json.dump(sample, file)

with open("sample.json", encoding="utf-8") as file:
    loaded = json.load(file)

print(loaded)
print(loaded["readings"][1] + 1)
```

Output:

```text
{'id': 'S1', 'readings': [6.4, 6.6], 'checked': True}
7.6
```

**Line by line:** `json.dump` writes the data. `json.load` reads it back, and the numbers are still numbers. No conversion is needed, unlike with CSV.

### Make it readable

```python continue
print(json.dumps(sample, indent=2))
```

Output:

```text
{
  "id": "S1",
  "readings": [
    6.4,
    6.6
  ],
  "checked": true
}
```

`dumps` ends in `s` for "string": it gives you text instead of writing a file. `indent=2` spreads it over several lines. Notice that JSON writes `true` in small letters.

## More examples

### Read JSON from text

```python
import json

text = '{"city": "Tamale", "temp_c": 33.5, "rain": null}'
weather = json.loads(text)
print(weather["city"], weather["temp_c"])
print(weather["rain"])
```

Output:

```text
Tamale 33.5
None
```

| Python | JSON |
|---|---|
| `True`, `False` | `true`, `false` |
| `None` | `null` |
| `"text"` or `'text'` | `"text"` only |

### Settings for an analysis

```python
import json

with open("settings.json", "w", encoding="utf-8") as file:
    json.dump({"min_height": 1, "max_height": 400}, file, indent=2)

with open("settings.json", encoding="utf-8") as file:
    settings = json.load(file)

heights = [150, -99, 1500, 162]
valid = [h for h in heights if settings["min_height"] <= h <= settings["max_height"]]
print(valid)
```

Output:

```text
[150, 162]
```

Now you can change the limits without touching the code, and the file is a record of what you used.

### Nested data

```python
import json

with open("sites.json", "w", encoding="utf-8") as file:
    json.dump(
        [
            {"site": "North", "birds": {"weaver": 12, "dove": 3}},
            {"site": "South", "birds": {"weaver": 5}},
        ],
        file,
    )

with open("sites.json", encoding="utf-8") as file:
    sites = json.load(file)

for site in sites:
    total = sum(site["birds"].values())
    doves = site["birds"].get("dove", 0)
    print(f"{site['site']}: {total} birds, {doves} doves")
```

Output:

```text
North: 15 birds, 3 doves
South: 5 birds, 0 doves
```

The sites have different species, which would be awkward in a CSV.

### Add to saved data

```python continue
sites.append({"site": "East", "birds": {"dove": 8}})
with open("sites.json", "w", encoding="utf-8") as file:
    json.dump(sites, file, indent=2)

with open("sites.json", encoding="utf-8") as file:
    print([site["site"] for site in json.load(file)])
```

Output:

```text
['North', 'South', 'East']
```

You can't append to a JSON file with mode `"a"`. Load it, change it, then save it all again.

### A scoreboard that remembers

```python
import json
from pathlib import Path


def load_scores(path):
    """Return saved scores, or an empty dictionary the first time."""
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


path = Path("scores.json")
for player in ["Ama", "Kofi", "Ama"]:
    scores = load_scores(path)
    scores[player] = scores.get(player, 0) + 1
    path.write_text(json.dumps(scores), encoding="utf-8")

print(load_scores(path))
```

Output:

```text
{'Ama': 2, 'Kofi': 1}
```

## CSV or JSON?

| Choose CSV when | Choose JSON when |
|---|---|
| The data is a simple table | The data is nested, or rows differ |
| Someone will open it in Excel | A program or website will read it |
| There are many rows | You are saving settings |

> **Coming from R?** The `jsonlite` package does this with `toJSON()` and `fromJSON()`.

## Common mistakes

**Tuples come back as lists, and number keys come back as text:**

```python
import json

data = {1: (5, 6)}
print(json.loads(json.dumps(data)))
```

Output:

```text
{'1': [5, 6]}
```

**Sets can't be saved:**

```python error
import json

print(json.dumps({"species": {"aphid"}}))
```

Output:

```text
TypeError: Object of type set is not JSON serializable
```

Convert the set first, with `sorted(my_set)`.

**Confusing `dump` with `dumps`.** Without the `s`, it works with files. With the `s`, it works with strings.

## Practical applications

Analysis settings, web data, saved progress and labels for image datasets.

## Exercises

**Level 1**

1. What does JSON's `null` become in Python?
2. Which function reads JSON from a **string**?

**Level 2**

3. Save a list of three crops with prices to `prices.json`. Load it and print the most expensive.
4. Load it again, add 5% to every price (rounded to 2 decimal places) and save it.

## Challenge

5. Convert the North and South sites above into a CSV with the columns `site`, `species` and `count`, with one row for each species at each site.

## Summary

`dump` and `load` work with files, `dumps` and `loads` with strings. Use JSON for nested data and settings.

## Further reading

- [json](https://docs.python.org/3/library/json.html)

[← Previous](04-csv-files.md) | [Stage overview](../README.md) | [Next: Excel and a full workflow →](06-excel-and-workflow.md)

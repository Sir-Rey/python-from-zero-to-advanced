# Lesson 2: Working with APIs

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/02-working-with-apis.ipynb)

## Learning objectives

- Read API documentation.
- Collect many pages of results.
- Retry, slow down and keep keys safe.

## Introduction

One request is easy. Ten thousand, spread over an hour, with a shaky connection and a limit on the server, need some care.

## The idea in plain English

Be a good guest. Read the house rules, don't knock every second, and if nobody answers, wait a little before you try again.

## Why it matters

Careless programs get blocked, and lose data halfway through.

## Reading the documentation

Look for five things:

1. The **base address** and the **endpoints** (the available paths)
2. The **parameters** each one accepts
3. Whether you need a **key**
4. The **limits** on the number of requests
5. The **terms of use**, and how to cite the data

## Real data: rain for a season

[Open-Meteo](https://open-meteo.com/) has historical weather, free for non-commercial use. This needs the internet:

```python download
import pandas as pd
import requests

response = requests.get(
    "https://archive-api.open-meteo.com/v1/archive",
    params={
        "latitude": 9.4,
        "longitude": -0.85,
        "start_date": "2025-06-01",
        "end_date": "2025-06-30",
        "daily": "precipitation_sum",
        "timezone": "UTC",
    },
    timeout=30,
)
response.raise_for_status()
rain = pd.DataFrame(response.json()["daily"])
print(rain["precipitation_sum"].sum(), "mm in June 2025")
```

## Pages

APIs rarely send 10,000 records at once. They send **pages**. We'll practise with a pretend API, so it works offline:

```python
RECORDS = [{"id": number} for number in range(1, 8)]


def fetch_page(page, size=3):
    """Pretend to be an API that returns one page."""
    start = (page - 1) * size
    return {"results": RECORDS[start : start + size], "has_more": start + size < len(RECORDS)}


print(fetch_page(1))
print(fetch_page(3))
```

Output:

```text
{'results': [{'id': 1}, {'id': 2}, {'id': 3}], 'has_more': True}
{'results': [{'id': 7}], 'has_more': False}
```

### Collect them all

```python continue
def fetch_all(fetch):
    """Yield the records from every page."""
    page = 1
    while True:
        answer = fetch(page)
        yield from answer["results"]
        if not answer["has_more"]:
            return
        page += 1


print([record["id"] for record in fetch_all(fetch_page)])
```

Output:

```text
[1, 2, 3, 4, 5, 6, 7]
```

A generator suits this perfectly: it asks for the next page only when needed.

## Try again, but wait longer

```python
def with_retries(action, attempts=4, sleep=print):
    """Run an action, and wait longer after each failure."""
    for attempt in range(attempts):
        try:
            return action()
        except ConnectionError:
            if attempt == attempts - 1:
                raise
            sleep(2**attempt)


answers = iter([ConnectionError(), ConnectionError(), "data"])


def unreliable():
    answer = next(answers)
    if isinstance(answer, Exception):
        raise answer
    return answer


print(with_retries(unreliable))
```

Output:

```text
1
2
data
```

The waits are 1, 2, 4... seconds. This is called **exponential backoff**. Here `sleep` only prints the number. In real use, pass `sleep=time.sleep`.

### Ready-made in Requests

```python
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

retry = Retry(total=4, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
session = requests.Session()
session.mount("https://", HTTPAdapter(max_retries=retry))
session.headers["User-Agent"] = "sorghum-study (you@example.com)"
print(session.get_adapter("https://example.com").max_retries.total)
```

Output:

```text
4
```

A **session** remembers your settings and reuses the connection, so many requests go faster.

## Slow down

```python
import time


class RateLimiter:
    """Keep at least a minimum time between requests."""

    def __init__(self, seconds):
        self.seconds = seconds
        self.last = None

    def wait(self):
        if self.last is not None:
            time.sleep(max(0, self.seconds - (time.monotonic() - self.last)))
        self.last = time.monotonic()


limiter = RateLimiter(0.05)
start = time.monotonic()
for _ in range(4):
    limiter.wait()
print(time.monotonic() - start >= 0.14)
```

Output:

```text
True
```

## Keys

Many APIs give you a **key**: a password for programs. Never write it in your code.

```python
import os


def auth_headers():
    """Return the headers with the API key, if there is one."""
    key = os.environ.get("WEATHER_API_KEY")
    if key is None:
        raise RuntimeError("Set WEATHER_API_KEY first")
    return {"Authorization": f"Bearer {key}"}


try:
    auth_headers()
except RuntimeError as error:
    print(error)
```

Output:

```text
Set WEATHER_API_KEY first
```

In Colab, keep it under **Secrets** (the key icon). Stage 10, Lesson 7 has the details.

## Never trust an answer blindly

```python
def read_temperature(answer):
    """Return the temperature, or explain what is wrong."""
    try:
        value = float(answer["current"]["temperature_2m"])
    except (KeyError, TypeError, ValueError) as error:
        raise ValueError(f"unexpected answer: {answer}") from error
    if not -60 <= value <= 60:
        raise ValueError(f"impossible temperature: {value}")
    return value


print(read_temperature({"current": {"temperature_2m": 31.2}}))
for bad in [{}, {"current": {"temperature_2m": 999}}]:
    try:
        read_temperature(bad)
    except ValueError as error:
        print(error)
```

Output:

```text
31.2
unexpected answer: {}
impossible temperature: 999.0
```

## Nested JSON to a table

```python
import pandas as pd

answer = [
    {"station": "N", "location": {"lat": 9.4, "lon": -0.8}, "rain": 12},
    {"station": "S", "location": {"lat": 5.6, "lon": -0.2}, "rain": 30},
]
table = pd.json_normalize(answer)
print(table.columns.tolist())
print(table["location.lat"].tolist())
```

Output:

```text
['station', 'rain', 'location.lat', 'location.lon']
[9.4, 5.6]
```

## Save as you go

```python
import json
from pathlib import Path


def collect(sites, fetch, path="weather.jsonl"):
    """Fetch each site once. Can be stopped and started again."""
    path = Path(path)
    lines = path.read_text(encoding="utf-8").splitlines() if path.exists() else []
    done = {json.loads(line)["site"] for line in lines}
    with path.open("a", encoding="utf-8") as file:
        for site in sites:
            if site not in done:
                file.write(json.dumps({"site": site, "rain": fetch(site)}) + "\n")
                print("fetched", site)


collect(["N", "S"], fetch=len)
collect(["N", "S", "E"], fetch=len)
```

Output:

```text
fetched N
fetched S
fetched E
```

The second run fetched only what was new. The file has one JSON record per line, a format called **JSON Lines**, so a crash loses almost nothing.

> **Coming from R?** `httr2` has `req_retry()` and `req_throttle()` for the same jobs.

## Common mistakes

- Ignoring code 429 ("too many requests").
- Keeping everything in memory and losing it in a crash.
- Assuming that an API will never change. Save the raw answers.

## Practical applications

Weather for every farm in a survey, or all records of a species from a biodiversity database.

## Exercises

**Level 1**

1. Why wait longer after each failure?
2. Where should an API key be kept?

**Level 2**

3. Get the June rain for two towns from Open-Meteo, and compare them.
4. Change `fetch_all` so that it stops after a maximum number of pages.

## Challenge

5. Write a function that fetches daily rain for a list of farms with coordinates. Use a session with retries, a rate limiter and saved progress.

## Summary

Read the rules, page through results, retry with growing waits, limit your speed, check the answers and save as you go.

## Further reading

- [Open-Meteo documentation](https://open-meteo.com/en/docs)
- [GBIF API](https://techdocs.gbif.org/en/openapi/) (biodiversity records)

[← Previous](01-how-the-web-works.md) | [Stage overview](../README.md) | [Next: SQL fundamentals →](03-sql-fundamentals.md)

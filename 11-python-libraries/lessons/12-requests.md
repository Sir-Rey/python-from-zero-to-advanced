# Lesson 12: Requests

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/11-python-libraries/12-requests.ipynb)

## Learning objectives

- Get data from the web with Python.
- Send options with a request.
- Handle problems politely.

## At a glance

| | |
|---|---|
| **What it is** | A library for talking to websites and web services |
| **Why it exists** | Python's built-in tools for this are clumsy |
| **Install** | `python -m pip install requests` |
| **Import** | `import requests` |
| **Main object** | The `Response` |
| **Limits** | It gets what the server sends. It doesn't click buttons or run a page's JavaScript |
| **Use it when** | You need weather data, a public dataset or an API |

## The idea in plain English

You're in a restaurant. You send an order to the kitchen (a **request**) and get a plate back (a **response**). An **API** is the menu: it lists what a program may ask for.

## Why it matters

Weather records, satellite data and gene databases are all a request away. Stage 13 covers APIs in more depth.

## A first request

This asks GitHub about the Python project. It needs the internet:

```python download
import requests

response = requests.get("https://api.github.com/repos/python/cpython", timeout=10)
print(response.status_code)
data = response.json()
print(data["full_name"], data["language"])
```

You should see:

```text
200
python/cpython Python
```

**Line by line:** `get` sends the request. `timeout=10` gives up after 10 seconds. Without it, your program could wait for ever. `status_code` 200 means "OK". `.json()` turns the answer into a dictionary.

| Code | Meaning |
|---|---|
| 200 | OK |
| 400 | Your request was wrong |
| 401 or 403 | Not allowed |
| 404 | Not found |
| 429 | Too many requests: slow down |
| 500 and above | The server has a problem |

## Weather for your field

[Open-Meteo](https://open-meteo.com/) is free for non-commercial use and needs no key:

```python download
import requests

response = requests.get(
    "https://api.open-meteo.com/v1/forecast",
    params={"latitude": 9.4, "longitude": -0.85, "daily": "temperature_2m_max", "timezone": "UTC"},
    timeout=10,
)
response.raise_for_status()
daily = response.json()["daily"]
for day, temperature in zip(daily["time"], daily["temperature_2m_max"]):
    print(day, temperature)
```

You get the highest temperature for each day of the coming week near Tamale. `raise_for_status` raises an error if the request failed.

## More examples (no internet needed)

### How params become an address

```python
import requests

request = requests.Request(
    "GET", "https://example.com/search", params={"crop": "sorghum", "year": 2026}
).prepare()
print(request.url)
```

Output:

```text
https://example.com/search?crop=sorghum&year=2026
```

`params` adds the options after a `?`, and takes care of spaces and special characters:

```python
import requests

request = requests.Request("GET", "https://example.com/search", params={"q": "bird damage & yield"})
print(request.prepare().url)
```

Output:

```text
https://example.com/search?q=bird+damage+%26+yield
```

### What a response looks like

We can build one by hand, to practise offline:

```python
import requests

response = requests.Response()
response.status_code = 200
response._content = b'{"site": "Tamale", "temps": [31, 33]}'
print(response.ok, response.json()["temps"])
```

Output:

```text
True [31, 33]
```

### An error response

```python error
import requests

response = requests.Response()
response.status_code = 404
response.reason = "Not Found"
response.url = "https://example.com/missing"
response.raise_for_status()
```

Output:

```text
requests.exceptions.HTTPError: 404 Client Error: Not Found for url: https://example.com/missing
```

### Handle the usual problems

```python
import requests


def get_json(url, **options):
    """Return the data from a URL, or None with a message."""
    try:
        response = requests.get(url, timeout=5, **options)
        response.raise_for_status()
        return response.json()
    except requests.Timeout:
        print("The server took too long")
    except requests.ConnectionError:
        print("Could not connect")
    except requests.HTTPError as error:
        print("The server refused:", error)
    return None


print(get_json("http://localhost:1/data"))
```

Output:

```text
Could not connect
None
```

Nothing is listening at that address, so we get a message and not a crash.

### Into pandas

```python
import pandas as pd

answer = {"daily": {"time": ["2026-06-14", "2026-06-15"], "temperature_2m_max": [31.2, 33.0]}}
weather = pd.DataFrame(answer["daily"])
weather["time"] = pd.to_datetime(weather["time"])
print(weather["temperature_2m_max"].mean().round(1), weather["time"].dt.day.tolist())
```

Output:

```text
32.1 [14, 15]
```

### Don't ask twice

```python
import json
from pathlib import Path


def cached(path, fetch):
    """Return saved data, or fetch and save it."""
    path = Path(path)
    if path.exists():
        print("from the file")
        return json.loads(path.read_text(encoding="utf-8"))
    print("from the web")
    data = fetch()
    path.write_text(json.dumps(data), encoding="utf-8")
    return data


for _ in range(2):
    print(cached("weather.json", lambda: {"temp": 31}))
```

Output:

```text
from the web
{'temp': 31}
from the file
{'temp': 31}
```

Saving answers is faster for you and kinder to the server. It also keeps a record of the exact data you used.

### Download a file

```python download
from pathlib import Path

import requests

url = "https://raw.githubusercontent.com/Sir-Rey/python-from-zero-to-advanced/main/datasets/sorghum_trial.csv"
response = requests.get(url, timeout=10)
response.raise_for_status()
Path("sorghum_trial.csv").write_bytes(response.content)
print(len(response.text.splitlines()), "lines")
```

`.content` gives raw bytes, for any kind of file. `.text` gives text.

## Good manners

- Read the service's rules and limits.
- Pause between requests with `time.sleep(1)`.
- Keep API keys out of your code (Stage 10, Lesson 7).
- Cite the data source in your work.

> **Coming from R?** The `httr2` package does the same job.

## Common mistakes

- No `timeout`.
- Calling `.json()` without checking that the request worked.
- Sending hundreds of requests in a fast loop.

## Practical applications

Adding rainfall to your trial data, or fetching gene sequences.

## Exercises

**Level 1**

1. What does status code 404 mean?
2. Why set a timeout?

**Level 2**

3. Get the forecast for your own town. You'll need its latitude and longitude.
4. Ask Open-Meteo for `precipitation_sum` as well, and put both columns into a DataFrame.

## Challenge

5. Write `rain_total(latitude, longitude)`, which returns the total rain forecast for the week. It should cache the answer and handle errors.

## Summary

Use `requests.get` with `params` and a `timeout`. Check the status, then use `.json()`. Save what you download.

## Further reading

- [Requests: Quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/)

[← Previous](11-opencv.md) | [Stage overview](../README.md) | [Next: Biopython →](13-biopython.md)

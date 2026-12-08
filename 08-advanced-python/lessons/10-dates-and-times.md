# Lesson 10: Dates and times

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/08-advanced-python/10-dates-and-times.ipynb)

## Learning objectives

- Create dates and convert them to and from text.
- Calculate with dates.
- Handle time zones.

## Introduction

How many days from sowing to harvest? Which photos were taken in June? Calendars are surprisingly awkward, with months of different lengths and leap years. Let Python handle them.

## The idea in plain English

A `date` is a day on the calendar. A `datetime` adds the time. A `timedelta` is a length of time, such as "90 days".

## Why it matters

Growth rates, sensor logs and image series all depend on correct dates.

## Simple examples

### Create a date

```python
from datetime import date

sown = date(2026, 6, 14)
print(sown)
print(sown.year, sown.month, sown.day)
```

Output:

```text
2026-06-14
2026 6 14
```

The order is year, month, day. For today, use `date.today()`.

### Days between dates

```python
from datetime import date

sown = date(2026, 6, 14)
harvested = date(2026, 10, 2)
season = harvested - sown
print(season)
print(season.days)
```

Output:

```text
110 days, 0:00:00
110
```

Subtracting two dates gives a `timedelta`.

### Add time

```python
from datetime import date, timedelta

sown = date(2026, 6, 14)
print("First weeding:", sown + timedelta(days=21))
print("Second weeding:", sown + timedelta(weeks=6))
```

Output:

```text
First weeding: 2026-07-05
Second weeding: 2026-07-26
```

### Impossible dates are refused

```python error
from datetime import date

date(2026, 2, 30)
```

Output:

```text
ValueError: day is out of range for month
```

## Dates and text

### From text

```python
from datetime import date, datetime

print(date.fromisoformat("2026-06-14"))
print(datetime.strptime("14/06/2026", "%d/%m/%Y").date())
print(datetime.strptime("2026-06-14 08:30", "%Y-%m-%d %H:%M"))
```

Output:

```text
2026-06-14
2026-06-14
2026-06-14 08:30:00
```

`strptime` reads text using a format that you describe:

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| `%Y` | Year, 2026 | `%H` | Hour, 00 to 23 |
| `%m` | Month, 01 to 12 | `%M` | Minute |
| `%d` | Day, 01 to 31 | `%S` | Second |
| `%B` | Month name | `%A` | Weekday name |

### To text

```python
from datetime import datetime

moment = datetime(2026, 6, 14, 8, 30)
print(moment.strftime("%d %B %Y"))
print(f"{moment:%Y-%m-%d_%H%M}")
print(moment.isoformat())
```

Output:

```text
14 June 2026
2026-06-14_0830
2026-06-14T08:30:00
```

`strftime` writes text, and an f-string accepts the same codes. The second form is ideal for file names, because it sorts correctly.

## More examples

### The day of the week and of the year

```python
from datetime import date

day = date(2026, 6, 14)
print(day.weekday(), day.strftime("%A"))
print(day.timetuple().tm_yday)
```

Output:

```text
6 Sunday
165
```

`weekday()` counts from Monday as 0. Day of the year is common in crop science.

### Sort and filter

```python
from datetime import date

visits = [date(2026, 7, 1), date(2026, 6, 14), date(2026, 6, 28)]
print(min(visits), max(visits))
print([str(day) for day in sorted(visits) if day.month == 6])
```

Output:

```text
2026-06-14 2026-07-01
['2026-06-14', '2026-06-28']
```

### A schedule

```python
from datetime import date, timedelta

start = date(2026, 6, 14)
for visit in range(4):
    day = start + timedelta(weeks=2 * visit)
    print(f"Visit {visit + 1}: {day:%d %b}")
```

Output:

```text
Visit 1: 14 Jun
Visit 2: 28 Jun
Visit 3: 12 Jul
Visit 4: 26 Jul
```

### Growth per day

```python
from datetime import date

measurements = [(date(2026, 6, 20), 12.0), (date(2026, 6, 27), 22.5), (date(2026, 7, 8), 44.5)]
for (day_1, height_1), (day_2, height_2) in zip(measurements, measurements[1:]):
    rate = (height_2 - height_1) / (day_2 - day_1).days
    print(f"{day_1:%d %b} to {day_2:%d %b}: {rate:.2f} cm per day")
```

Output:

```text
20 Jun to 27 Jun: 1.50 cm per day
27 Jun to 08 Jul: 2.00 cm per day
```

The gaps are 7 and 11 days. Using real dates gives a fair comparison.

### Durations in hours

```python
from datetime import datetime

start = datetime(2026, 6, 14, 22, 15)
end = datetime(2026, 6, 15, 6, 45)
print(end - start)
print((end - start).total_seconds() / 3600)
```

Output:

```text
8:30:00
8.5
```

### A time zone

```python
from datetime import datetime, timedelta, timezone

utc = datetime(2026, 6, 14, 12, 0, tzinfo=timezone.utc)
kenya = timezone(timedelta(hours=3))
print(utc.isoformat())
print(utc.astimezone(kenya).isoformat())
```

Output:

```text
2026-06-14T12:00:00+00:00
2026-06-14T15:00:00+03:00
```

It is the same moment, shown by two clocks. Store times in UTC, the world's reference time, and convert them for display. For named zones such as `"Africa/Accra"`, see the `zoneinfo` module. (On Windows, it also needs the `tzdata` package.)

### Read several formats

```python
from datetime import date, datetime


def parse_date(text: str) -> date | None:
    """Try several formats and return a date, or None."""
    for pattern in ["%Y-%m-%d", "%d/%m/%Y", "%d %b %Y"]:
        try:
            return datetime.strptime(text.strip(), pattern).date()
        except ValueError:
            continue
    return None


for text in ["2026-06-14", "14/06/2026", "14 Jun 2026", "mid June"]:
    print(f"{text} -> {parse_date(text)}")
```

Output:

```text
2026-06-14 -> 2026-06-14
14/06/2026 -> 2026-06-14
14 Jun 2026 -> 2026-06-14
mid June -> None
```

> **Coming from R?** These match `as.Date(x, format = ...)`, `difftime()` and `format()`. The codes are mostly the same.

## Common mistakes

- **Ambiguous text.** Is `03/04/2026` in March or April? Record dates as `2026-04-03`.
- **Sorting dates as text in day-first format.** `"14/06"` comes after `"02/10"`. Convert them first.
- **`%m` and `%M`.** Small `m` is the month, and capital `M` is the minute.
- **Mixing times with and without a time zone.** Python refuses to compare them.

## Practical applications

Days after sowing, schedules for field visits, and matching photos with weather data.

## Exercises

**Level 1**

1. What type do you get from `date_1 - date_2`?
2. Which code gives the full month name?

**Level 2**

3. A variety matures in 115 days. If it was sown on 20 June 2026, when should it be harvested? Print it as `13 October 2026` style text.
4. Convert `["14/06/2026", "02/10/2025"]` to dates, and sort them.

## Challenge

5. From names such as `2026-06-14_plot3.jpg`, group photos by month and print the number in each.

## Summary

Use `date`, `datetime` and `timedelta`. Read text with `strptime`, and write it with `strftime`. Record dates as year-month-day.

## Further reading

- [datetime](https://docs.python.org/3/library/datetime.html)

[← Previous](09-regular-expressions.md) | [Stage overview](../README.md) | [Next: Stage 08 assessment →](../assessment.md)

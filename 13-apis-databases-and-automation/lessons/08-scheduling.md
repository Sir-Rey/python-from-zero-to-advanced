# Lesson 8: Scheduling scripts

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/13-apis-databases-and-automation/08-scheduling.ipynb)

## Learning objectives

- Write a script that can run unattended.
- Schedule it on Windows, macOS, Linux or GitHub.
- Notice when it fails.

## Introduction

Your script downloads yesterday's weather. Will you remember to run it every morning for five months? The computer will.

## The idea in plain English

A scheduler is an alarm clock that starts programs. But nobody will be watching, so the program must look after itself.

## Why it matters

A gap in a daily record usually can't be filled later.

## A script fit for a schedule

1. It asks **no questions** (no `input`).
2. It uses **full paths**, because it may start in another folder.
3. It writes a **log**.
4. It can **run twice** without harm.
5. It reports success or failure with an **exit code**: 0 is good, anything else is bad.

### A good skeleton

```python exercise
"""Download yesterday's weather. Meant to run once a day."""

import logging
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
logging.basicConfig(
    filename=HERE / "weather.log", level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s"
)


def main():
    logging.info("started")
    # do the work here
    logging.info("finished")


if __name__ == "__main__":
    try:
        main()
    except Exception:
        logging.exception("failed")
        sys.exit(1)
```

### Exit codes

```python
import subprocess
import sys

good = subprocess.run([sys.executable, "-c", "print('done')"], capture_output=True, text=True)
bad = subprocess.run([sys.executable, "-c", "import sys; sys.exit(1)"])
print(good.returncode, good.stdout.strip(), bad.returncode)
```

Output:

```text
0 done 1
```

`subprocess.run` starts another program. Schedulers look at the exit code to see whether it worked.

### Only once a day

```python
from datetime import date
from pathlib import Path


def run_once_a_day(work, marker, today):
    """Do the work unless it has already been done today."""
    marker = Path(marker)
    if marker.exists() and marker.read_text(encoding="utf-8") == str(today):
        return "already done"
    result = work()
    marker.write_text(str(today), encoding="utf-8")
    return result


for day in [date(2026, 6, 14), date(2026, 6, 14), date(2026, 6, 15)]:
    print(run_once_a_day(lambda: "worked", "last_run.txt", day))
```

Output:

```text
worked
already done
worked
```

The marker is written only **after** the work succeeds, so a failed run is tried again.

### Fill the gaps

```python
from datetime import date, timedelta


def missing_days(saved, start, end):
    """Return the days that still need to be collected."""
    days = (start + timedelta(days=n) for n in range((end - start).days + 1))
    return [str(day) for day in days if day not in saved]


saved = {date(2026, 6, 1), date(2026, 6, 2), date(2026, 6, 5)}
print(missing_days(saved, date(2026, 6, 1), date(2026, 6, 6)))
```

Output:

```text
['2026-06-03', '2026-06-04', '2026-06-06']
```

If the laptop was off for three days, the next run catches up. This is far more robust than "get yesterday".

### Don't run twice at once

```python
from contextlib import contextmanager
from pathlib import Path


@contextmanager
def only_one(path):
    """Refuse to start if another copy is running."""
    path = Path(path)
    try:
        path.touch(exist_ok=False)
    except FileExistsError:
        raise RuntimeError("already running") from None
    try:
        yield
    finally:
        path.unlink()


with only_one("job.lock"):
    try:
        with only_one("job.lock"):
            print("never reached")
    except RuntimeError as error:
        print(error)
print(Path("job.lock").exists())
```

Output:

```text
already running
False
```

After a power cut the lock file may be left behind. Then delete it by hand.

## Schedule it

### Windows: Task Scheduler

1. Open **Task Scheduler** and choose **Create Basic Task**.
2. Choose **Daily** and a time.
3. Choose **Start a program**.
4. **Program:** the full path of your Python. (In VS Code, run `import sys; print(sys.executable)` to find it.)
5. **Arguments:** the full path of your script, in quotation marks.
6. **Start in:** the folder of the script.
7. Right-click the task and choose **Run** to test it.

### macOS and Linux: cron

Run `crontab -e`, and add a line:

```text
30 6 * * * /home/ama/weather/.venv/bin/python /home/ama/weather/get_weather.py
```

The five parts are minute, hour, day of the month, month and weekday. `*` means "every", so this runs at 6:30 each day.

### Read a cron line

```python
def explain_cron(line):
    """Describe a simple daily or weekly cron schedule."""
    minute, hour, _, _, weekday = line.split()[:5]
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    when = "every day" if weekday == "*" else f"every {days[int(weekday)]}"
    return f"{when} at {int(hour):02d}:{int(minute):02d}"


print(explain_cron("30 6 * * *"))
print(explain_cron("0 17 * * 5"))
```

Output:

```text
every day at 06:30
every Friday at 17:00
```

### GitHub Actions

This runs on GitHub's computers, even when yours is off:

```yaml
name: Daily weather

on:
  schedule:
    - cron: "30 6 * * *"
  workflow_dispatch:

permissions:
  contents: write

jobs:
  collect:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: python -m pip install requests
      - run: python get_weather.py
      - run: |
          git config user.name "weather-bot"
          git config user.email "bot@example.com"
          git add data
          git diff --cached --quiet || git commit -m "Add weather"
          git push
```

Times are in UTC, and runs can start late. `workflow_dispatch` adds a button to start it by hand. In public repositories, GitHub pauses scheduled workflows after 60 days without activity.

**Colab can't do this.** Its sessions stop when you leave.

## Is it still working?

```python
from datetime import datetime, timedelta


def is_stale(last_success, now, limit_hours=36):
    """Return True if the last success was too long ago."""
    return now - last_success > timedelta(hours=limit_hours)


now = datetime(2026, 6, 20, 8)
print(is_stale(datetime(2026, 6, 19, 6, 30), now), is_stale(datetime(2026, 6, 16, 6, 30), now))
```

Output:

```text
False True
```

The worst failure is a silent one. Check the **age** of your newest data, not only the error log.

### Simple repeats while a program runs

```python
import time


def repeat(action, every, times, sleep=time.sleep):
    """Run an action several times with a pause in between."""
    for number in range(times):
        if number:
            sleep(every)
        action(number)


repeat(lambda n: print("reading", n), every=60, times=3, sleep=lambda seconds: None)
```

Output:

```text
reading 0
reading 1
reading 2
```

This suits a sensor that's read every minute while the script stays open.

> **Coming from R?** The packages `taskscheduleR` and `cronR` set up the same tools.

## Common mistakes

- Relative paths, which work in VS Code and fail in the scheduler.
- A laptop that's asleep at 6:30.
- Never checking the log until the season is over.

## Practical applications

Daily weather, nightly backups and a weekly report.

## Exercises

**Level 1**

1. What does exit code 0 mean?
2. When does `0 7 * * 1` run?

**Level 2**

3. Write a script that adds the current time to a log file, and schedule it to run every day. Check it after two days.
4. Change `missing_days` so that it also skips days in the future.

## Challenge

5. Build a daily weather collector for your field site. It should fill gaps, store the data in SQLite, write a log, and run by itself for a week.

## Summary

Scripts that run alone need full paths, logs, exit codes and a way to catch up. Check that new data keeps arriving.

## Further reading

- [GitHub Actions: schedule](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)
- [crontab.guru](https://crontab.guru/)

[← Previous](07-automating-reports.md) | [Stage overview](../README.md) | [Next: Stage 13 assessment →](../assessment.md)

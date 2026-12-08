# Lesson 7: Logging and configuration

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/07-logging-and-configuration.ipynb)

## Learning objectives

- Record what a program does with `logging`.
- Keep settings outside the code.
- Keep passwords and keys safe.

## Introduction

Your program processed 5,000 images overnight, and 12 failed. Which ones, and why? With `print`, the messages may be long gone. With **logging**, they're in a file, with the time.

## The idea in plain English

A log is a ship's logbook: each entry has a time, a level of importance and a message.

| Level | Use it for |
|---|---|
| `DEBUG` | Details for finding bugs |
| `INFO` | Normal progress |
| `WARNING` | Something odd, but carrying on |
| `ERROR` | Something failed |
| `CRITICAL` | The program can't continue |

## Why it matters

You choose how much to see without deleting any `print` lines, and you have a record for your methods section.

## Simple examples

```python
import logging
import sys

logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s", stream=sys.stdout, force=True)

logging.debug("reading pixel values")
logging.info("processing image 1")
logging.warning("image 2 is very dark")
logging.error("image 3 could not be opened")
```

Output:

```text
INFO: processing image 1
WARNING: image 2 is very dark
ERROR: image 3 could not be opened
```

The debug message is hidden, because the level is `INFO`. `stream=sys.stdout` shows messages in the normal output, and `force=True` replaces any earlier setup, which helps in notebooks.

### Show more

```python continue
logging.getLogger().setLevel(logging.DEBUG)
logging.debug("now visible")
```

Output:

```text
DEBUG: now visible
```

### A logger for each module

```python continue
logger = logging.getLogger("bird_damage.images")
logging.basicConfig(level=logging.INFO, format="%(name)s | %(message)s", stream=sys.stdout, force=True)
logger.info("started")
```

Output:

```text
bird_damage.images | started
```

In a real module, write `logger = logging.getLogger(__name__)`. The name then shows where each message came from.

### Values in messages

```python continue
name, width = "leaf_01.jpg", 1920
logger.info("%s is %d pixels wide", name, width)
```

Output:

```text
bird_damage.images | leaf_01.jpg is 1920 pixels wide
```

Logging has its own way to fill in values, with `%s` for text and `%d` for whole numbers. f-strings work too.

## More examples

### Log to a file

```python
import logging
from pathlib import Path

handler = logging.FileHandler("run.log", mode="w", encoding="utf-8")
handler.setFormatter(logging.Formatter("%(levelname)s %(message)s"))
logger = logging.getLogger("analysis")
logger.setLevel(logging.INFO)
logger.handlers = [handler]
logger.propagate = False

logger.info("24 plots loaded")
logger.warning("3 plots have missing values")
handler.close()
print(Path("run.log").read_text(encoding="utf-8"))
```

Output:

```text
INFO 24 plots loaded
WARNING 3 plots have missing values
```

A **handler** decides where messages go. Add `%(asctime)s` to the format to include the time.

### Log an error with its traceback

```python
import logging
import sys

logging.basicConfig(format="%(levelname)s %(message)s", stream=sys.stdout, force=True)
failed = []
for value in ["4.2", "n/a", "5.0"]:
    try:
        float(value)
    except ValueError:
        logging.error("could not read %r", value)
        failed.append(value)
print(failed)
```

Output:

```text
ERROR could not read 'n/a'
['n/a']
```

Inside an `except` block, `logging.exception(...)` also records the full traceback.

## Configuration

Settings that change, such as limits and folders, belong in a file. Then you can change them without touching the code.

```python
import tomllib
from pathlib import Path

Path("config.toml").write_text(
    """
[images]
folder = "data/raw"
extensions = [".jpg", ".png"]

[limits]
max_damage = 100
""",
    encoding="utf-8",
)

with open("config.toml", "rb") as file:
    config = tomllib.load(file)
print(config["images"]["extensions"])
print(config["limits"]["max_damage"])
```

Output:

```text
['.jpg', '.png']
100
```

TOML files are opened in `"rb"` mode (read binary).

### Check settings once, at the start

```python continue
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    folder: str
    max_damage: float

    def __post_init__(self):
        if not 0 < self.max_damage <= 100:
            raise ValueError(f"max_damage must be above 0 and up to 100, got {self.max_damage}")


settings = Settings(config["images"]["folder"], config["limits"]["max_damage"])
print(settings)
```

Output:

```text
Settings(folder='data/raw', max_damage=100)
```

## Environment variables

An **environment variable** is a setting stored by the operating system, outside your project. It is the right place for passwords and API keys.

```python
import os

os.environ["COURSE_DEMO_REGION"] = "north"
print(os.environ["COURSE_DEMO_REGION"])
print(os.environ.get("COURSE_DEMO_MISSING", "a default"))
```

Output:

```text
north
a default
```

(Normally you don't set them in code. We do it here for the demonstration.)

### A clear message when one is missing

```python error
import os


def require(name):
    """Return an environment variable, or explain that it's missing."""
    value = os.environ.get(name)
    if value is None:
        raise RuntimeError(f"Please set the environment variable {name}")
    return value


require("COURSE_DEMO_API_KEY")
```

Output:

```text
RuntimeError: Please set the environment variable COURSE_DEMO_API_KEY
```

### Hide secrets in output

```python
def hide(secret):
    """Show only the last four characters."""
    return "*" * 8 + secret[-4:]


print(hide("not-a-real-key-1234"))
```

Output:

```text
********1234
```

### Where to keep secrets

- **VS Code:** put them in a file called `.env`, as `API_KEY=...`, and add `.env` to `.gitignore`. The `python-dotenv` package loads it.
- **Colab:** use the key icon (**Secrets**) on the left. Then `from google.colab import userdata` and `userdata.get("API_KEY")`.

> **If you ever push a secret to GitHub, cancel that key at once** and create a new one. Deleting the file isn't enough, because it remains in the history.

> **Coming from R?** `.env` is like `.Renviron`, and `os.environ.get` is like `Sys.getenv()`.

## Common mistakes

- **Writing a password in the code**, "just for now".
- **Logging personal or secret information.**
- **Logging everything as ERROR.** Then nobody notices the real ones.

## Practical applications

Overnight image processing, and using weather or map services that need a key.

## Exercises

**Level 1**

1. Which level fits "file 7 of 200 finished"?
2. Where should an API key be stored?

**Level 2**

3. Write a loop that processes `[10, 0, 5]` by dividing 100 by each number. Log successes as INFO and problems as ERROR.
4. Write a `config.toml` with a minimum and maximum height, and use it to filter a list.

## Challenge

5. Set up a logger with two handlers: the screen shows warnings and above, while the file gets everything.

## Summary

Use logging for progress and problems. Keep settings in a file, and secrets in environment variables.

## Further reading

- [Logging HOWTO](https://docs.python.org/3/howto/logging.html)
- [tomllib](https://docs.python.org/3/library/tomllib.html)

[← Previous](06-better-tests.md) | [Stage overview](../README.md) | [Next: Git workflows →](08-git-workflows.md)

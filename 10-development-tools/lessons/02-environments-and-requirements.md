# Lesson 2: Environments and requirements

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/02-environments-and-requirements.ipynb)

## Learning objectives

- Create an environment from VS Code.
- Record a project's packages.
- Rebuild a project on another computer.

## Introduction

"It works on my computer" isn't enough. Your supervisor, a reviewer or you next year must be able to run it too.

## The idea in plain English

An **environment** is a separate kitchen for each project. `requirements.txt` is the shopping list that lets anyone stock an identical kitchen.

## Why it matters

Results can change between package versions. Reproducible science needs a record of what you used.

## Create an environment in VS Code

1. Open your project folder.
2. Press `Ctrl+Shift+P` and choose **Python: Create Environment**.
3. Choose **Venv** (or **Conda**), then a Python version.
4. VS Code creates a `.venv` folder and selects it. New terminals use it automatically.

With Venv, you can also tick a `requirements.txt` file to install straight away.

**In Colab**, every session is already a fresh environment. Install what you need in the first cell.

### Am I inside an environment?

```python
import sys


def in_venv():
    """Return True inside a venv. (Conda environments also give False.)"""
    return sys.prefix != sys.base_prefix


print(type(in_venv()).__name__)
```

Output:

```text
bool
```

## requirements.txt

```text
# Packages for the bird damage analysis
pandas>=2.2,<4
matplotlib>=3.9
requests==2.32.3
```

| Symbol | Meaning |
|---|---|
| `==2.32.3` | Exactly this version |
| `>=2.2` | This version or newer |
| `<4` | Older than this |
| `~=2.2` | 2.2 or newer, but older than 3 |

Install everything in it:

```console
python -m pip install -r requirements.txt
```

Save the exact versions you have now:

```console
python -m pip freeze > requirements-lock.txt
```

**A good habit:** write the packages you use directly in `requirements.txt`. For a published result, also save the full list from `freeze`.

### Read one with Python

```python
import re
from pathlib import Path

Path("requirements.txt").write_text(
    "# analysis\npandas>=2.2\nrequests==2.32.3\n\nmatplotlib\n", encoding="utf-8"
)

for line in Path("requirements.txt").read_text(encoding="utf-8").splitlines():
    line = line.split("#")[0].strip()
    if line:
        name, rule = re.fullmatch(r"([A-Za-z0-9_.-]+)(.*)", line).groups()
        print(name, rule or "(any version)")
```

Output:

```text
pandas >=2.2
requests ==2.32.3
matplotlib (any version)
```

### Record the versions used for a result

```python
import json
import platform
from importlib.metadata import version


def environment_report(packages):
    return {
        "python": platform.python_version(),
        "system": platform.system(),
        "packages": {name: version(name) for name in packages},
    }


report = environment_report(["pytest"])
print(sorted(report))
text = json.dumps(report, indent=2)
print(text.startswith("{"))
```

Output:

```text
['packages', 'python', 'system']
True
```

Save such a report next to your results, and you'll always know how they were made.

## pyproject.toml

Modern projects keep their information and tool settings in one file, `pyproject.toml`. TOML is a simple format for settings.

```toml
[project]
name = "bird-damage"
version = "0.1.0"
description = "Tools for measuring bird damage in sorghum"
requires-python = ">=3.11"
dependencies = ["pandas>=2.2"]

[tool.ruff]
line-length = 100
```

### Read TOML

```python
import tomllib

text = """
[project]
name = "bird-damage"
version = "0.1.0"
dependencies = ["pandas>=2.2"]

[tool.ruff]
line-length = 100
"""
settings = tomllib.loads(text)
print(settings["project"]["name"])
print(settings["project"]["dependencies"])
print(settings["tool"]["ruff"]["line-length"])
```

Output:

```text
bird-damage
['pandas>=2.2']
100
```

Sections become dictionaries. `tomllib` needs Python 3.11 or later.

### Which file do I need?

| Project | Use |
|---|---|
| A notebook or a short analysis | `requirements.txt` |
| A package that others install | `pyproject.toml` |
| A published result | Also a list of exact versions |

### Check that versions match

```python
def compare(expected, actual):
    """Return the packages whose versions differ."""
    return {
        name: (wanted, actual.get(name, "missing"))
        for name, wanted in expected.items()
        if actual.get(name) != wanted
    }


expected = {"pandas": "2.2.3", "numpy": "2.1.0"}
actual = {"pandas": "2.3.0"}
print(compare(expected, actual))
```

Output:

```text
{'pandas': ('2.2.3', '2.3.0'), 'numpy': ('2.1.0', 'missing')}
```

## Rebuild a project on a new computer

1. Download or clone it.
2. Open the folder in VS Code.
3. Create an environment.
4. Install from `requirements.txt`.
5. Run the tests.

If that works, your project is reproducible.

> **Coming from R?** `requirements.txt` plays the part of `renv.lock`, and `pyproject.toml` is like a package's `DESCRIPTION` file.

## Common mistakes

- **Committing `.venv` to Git.** It is large and works only on your computer. Put it in `.gitignore`.
- **Using one environment for everything.** Sooner or later, two projects need different versions.
- **Moving a `.venv` folder.** Delete it and make a new one.

## Practical applications

Sharing your thesis code so that an examiner can run it.

## Exercises

**Level 1**

1. What does `pandas>=2,<3` allow?
2. Should `.venv` be in Git?

**Level 2**

3. Create a new folder with an environment, and install `requests`. Save a `requirements.txt`.
4. Read a `pyproject.toml` with `tomllib`, and print its Python requirement.

## Challenge

5. Delete the `.venv` from exercise 3. Rebuild it using only `requirements.txt`, and check that `requests` works.

## Summary

Use one environment for each project. Record your packages, and test that you can rebuild from the list.

## Further reading

- [VS Code: Python environments](https://code.visualstudio.com/docs/python/environments)
- [Writing your pyproject.toml](https://packaging.python.org/en/latest/guides/writing-pyproject-toml/)

[← Previous](01-packages-and-pip.md) | [Stage overview](../README.md) | [Next: Project structure and packages →](03-project-structure.md)

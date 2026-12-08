# Lesson 3: Project structure and packages

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/03-project-structure.ipynb)

## Learning objectives

- Organise a project into folders.
- Turn your functions into a package.
- Install your own package.

## Introduction

One notebook with 80 cells is hard to test, reuse or explain. A clear structure lets anyone find their way, including you after a holiday.

## The idea in plain English

A good kitchen has a place for ingredients, a place for tools and a place for finished dishes. A good project does too.

## Why it matters

When code is separate from data and results, you can delete all the results and make them again with one command.

## A structure for an analysis

```text
bird-damage/
├── README.md              What it is and how to run it
├── requirements.txt       Packages
├── .gitignore
├── data/
│   ├── raw/               Original files: never change these
│   └── clean/             Made by your code
├── notebooks/             Exploring
├── src/
│   └── bird_damage/       Your package
│       ├── __init__.py
│       ├── cleaning.py
│       └── stats.py
├── tests/                 Tests
└── results/               Tables and figures, made by your code
```

Start smaller if you like. A script, a `data` folder and a README are enough for a small job.

### Create it with code

```python
from pathlib import Path


def create_project(name):
    """Create the folders for an analysis project."""
    root = Path(name)
    for folder in ["data/raw", "data/clean", "notebooks", "src", "tests", "results"]:
        (root / folder).mkdir(parents=True, exist_ok=True)
    readme = root / "README.md"
    if not readme.exists():
        readme.write_text(f"# {name}\n", encoding="utf-8")
    return root


root = create_project("bird-damage")
print(sorted(path.name for path in root.iterdir()))
```

Output:

```text
['README.md', 'data', 'notebooks', 'results', 'src', 'tests']
```

## Make a package

A package is a folder of modules with a file called `__init__.py`. Let's build one:

```python
from pathlib import Path

package = Path("bird_damage")
package.mkdir(exist_ok=True)
(package / "__init__.py").write_text(
    '"""Tools for measuring bird damage."""\n\n'
    "from bird_damage.stats import damage_percent\n\n"
    '__version__ = "0.1.0"\n',
    encoding="utf-8",
)
(package / "stats.py").write_text(
    '''"""Calculations."""


def damage_percent(missing, total):
    """Return the percentage of grain that is missing."""
    if total <= 0:
        raise ValueError("total must be above 0")
    return missing / total * 100
''',
    encoding="utf-8",
)
(package / "cleaning.py").write_text(
    '''"""Cleaning."""


def clean_name(text):
    """Return a tidy variety name."""
    return text.strip().title()
''',
    encoding="utf-8",
)
print(sorted(path.name for path in package.glob("*.py")))
```

Output:

```text
['__init__.py', 'cleaning.py', 'stats.py']
```

In VS Code, you would simply create these files yourself.

### Use it

```python continue
import bird_damage
from bird_damage.cleaning import clean_name

print(bird_damage.__version__)
print(bird_damage.damage_percent(30, 400))
print(clean_name("  sorghum a "))
```

Output:

```text
0.1.0
7.5
Sorghum A
```

`__init__.py` runs when the package is imported. Because it imports `damage_percent`, people can use it directly from `bird_damage`.

### Help works too

```python continue
print(bird_damage.__doc__)
print(bird_damage.damage_percent.__doc__)
```

Output:

```text
Tools for measuring bird damage.
Return the percentage of grain that is missing.
```

### Import from a module in the same package

```python continue
(package / "report.py").write_text(
    '''"""Reports."""

from bird_damage.stats import damage_percent


def describe(name, missing, total):
    """Return a sentence about one panicle."""
    return f"{name}: {damage_percent(missing, total):.1f}% damaged"
''',
    encoding="utf-8",
)

from bird_damage.report import describe

print(describe("Panicle 1", 120, 480))
```

Output:

```text
Panicle 1: 25.0% damaged
```

## Make it installable

Put the package in `src/`, and add this `pyproject.toml` to the project's main folder:

```toml
[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[project]
name = "bird-damage"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = []
```

Then, in the VS Code terminal:

```console
python -m pip install --editable .
```

The dot means "this folder". **Editable** means that changes to your code take effect without reinstalling. Now `import bird_damage` works from any notebook that uses this environment.

## A program with commands

```python
import argparse


def build_parser():
    parser = argparse.ArgumentParser(description="Calculate bird damage")
    parser.add_argument("missing", type=int, help="missing grains")
    parser.add_argument("total", type=int, help="total grains")
    parser.add_argument("--decimals", type=int, default=1)
    return parser


arguments = build_parser().parse_args(["30", "400", "--decimals", "2"])
print(f"{arguments.missing / arguments.total * 100:.{arguments.decimals}f}%")
```

Output:

```text
7.50%
```

In a real script, call `parse_args()` with nothing in the brackets. It then reads what the user typed in the terminal, such as `python damage.py 30 400 --decimals 2`.

### Paths that always work

```python exercise
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
DATA = PROJECT / "data" / "raw"
```

`__file__` is the location of the script itself, so this works wherever the program is started from. (It doesn't exist in notebooks.)

## Common mistakes

- **Changing files in `data/raw`.** Keep them exactly as you received them.
- **Hyphens in package folders.** `import bird-damage` is a syntax error. Use underscores for the folder.
- **Circular imports**, where A imports B and B imports A. Move the shared part to a third module.
- **`utils.py` with everything in it.** Name modules after what they do.

> **Coming from R?** An R package has `R/`, `tests/` and `DESCRIPTION`. Here they are `src/`, `tests/` and `pyproject.toml`.

## Practical applications

Moving the useful functions out of your notebooks, so that your next project can import them.

## Exercises

**Level 1**

1. What turns a folder into a regular package?
2. Why should `data/raw` never be changed?

**Level 2**

3. Create a package `plant_tools` with a module `convert.py` that contains `cm_to_m`. Import it and use it.
4. Change `__init__.py` so that `from plant_tools import cm_to_m` works.

## Challenge

5. Turn your DNA toolkit from Stage 04 into an installable package with a `pyproject.toml`. Install it in editable mode, and import it from a notebook in another folder.

## Summary

Separate data, code, tests and results. A package is a folder of modules, and `pyproject.toml` makes it installable.

## Further reading

- [Packaging Python Projects](https://packaging.python.org/en/latest/tutorials/packaging-projects/)
- [argparse tutorial](https://docs.python.org/3/howto/argparse.html)

[← Previous](02-environments-and-requirements.md) | [Stage overview](../README.md) | [Next: Clean code: PEP 8 and Ruff →](04-clean-code.md)

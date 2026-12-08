# Lesson 1: Packages and pip

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/01-packages-and-pip.ipynb)

## Learning objectives

- Explain modules, packages and libraries.
- Install a package in VS Code and in Colab.
- Check what is installed.

## Introduction

So far you've used only what comes with Python. Hundreds of thousands of free packages are waiting on the internet, including everything you need for data analysis and image processing.

## The idea in plain English

- A **module** is one `.py` file: a single tool.
- A **package** is a folder of modules: a toolbox.
- A **library** is a general word for a collection of tools.
- **PyPI** (the Python Package Index) is the shop.
- **pip** is the delivery service.

## Why it matters

Why spend a month writing image-processing code when thousands of people have already tested OpenCV?

## Install a package

**In VS Code**, choose **Terminal > New Terminal** and type:

```console
python -m pip install pandas
```

**In a notebook**, in VS Code or Colab, run this in a cell:

```text
%pip install pandas
```

`%` marks a notebook command, not Python code. Many packages are already installed in Colab.

**With Anaconda**, you can use `conda install pandas` instead. Use conda first, and pip only for what conda doesn't have.

## Which Python am I using?

Most "it's installed but Python can't find it" problems come from having several Pythons. Ask:

```python
import sys

print(sys.version_info >= (3, 10))
print(len(sys.executable) > 0)
```

Output:

```text
True
True
```

Run `print(sys.executable)` on your own computer to see the full location. It should be the Python you selected in VS Code.

### Why python -m pip?

`python -m pip` means "use the pip that belongs to **this** Python". Plain `pip` might belong to another one.

## Check what is installed

```python
from importlib.metadata import PackageNotFoundError, version


def installed(name):
    """Return the version of a package, or None."""
    try:
        return version(name)
    except PackageNotFoundError:
        return None


print(installed("pytest") is not None)
print(installed("no-such-package-xyz"))
```

Output:

```text
True
None
```

### Check a list before you start

```python continue
def missing(names):
    return [name for name in names if installed(name) is None]


print(missing(["pytest", "no-such-package-xyz"]))
```

Output:

```text
['no-such-package-xyz']
```

### Compare versions properly

```python
def as_numbers(version_text):
    return tuple(int(part) for part in version_text.split("."))


print("1.10.0" > "1.9.0")
print(as_numbers("1.10.0") > as_numbers("1.9.0"))
```

Output:

```text
False
True
```

As text, `"1.10"` comes before `"1.9"`. As numbers, it's right.

## Useful commands

| Command | What it does |
|---|---|
| `python -m pip install pandas` | Installs the newest version |
| `python -m pip install "pandas>=2,<4"` | Installs a version within limits |
| `python -m pip install --upgrade pandas` | Updates it |
| `python -m pip uninstall pandas` | Removes it |
| `python -m pip list` | Lists everything installed |
| `python -m pip show pandas` | Shows details |

### Version numbers

In `2.3.1`, the parts are **major.minor.patch**. A new major version may break your code. A new patch should only fix bugs.

```python
def describe_update(old, new):
    old_parts, new_parts = old.split("."), new.split(".")
    for name, a, b in zip(["major", "minor", "patch"], old_parts, new_parts):
        if a != b:
            return name
    return "none"


print(describe_update("2.3.1", "3.0.0"))
print(describe_update("2.3.1", "2.3.2"))
```

Output:

```text
major
patch
```

### Offer a fallback

```python
try:
    import no_such_fast_library as engine
except ImportError:
    import statistics as engine

print(engine.__name__, engine.mean([4, 6]))
```

Output:

```text
statistics 5
```

### The install name can differ from the import name

| Install | Import |
|---|---|
| `opencv-python` | `cv2` |
| `scikit-learn` | `sklearn` |
| `pillow` | `PIL` |
| `biopython` | `Bio` |

## Is a package safe?

Anyone can publish on PyPI, so before you install something:

- Check the spelling. Criminals publish packages with names close to popular ones.
- Look for a documentation site, recent releases and many users.
- Prefer packages recommended by sources you trust.

> **Coming from R?** PyPI is like CRAN, though its packages aren't reviewed. `pip install` is `install.packages()`, and `import` is `library()`.

## Common mistakes

- **Typing `pip install` in the middle of Python code.** It's a terminal command.
- **Installing into a different Python** from the one you run.
- **Not restarting the notebook** after installing or updating a package.

## Practical applications

Setting up the libraries for Stage 11.

## Exercises

**Level 1**

1. What is the difference between a module and a package?
2. How do you install the package that you import as `cv2`?

**Level 2**

3. Print the version of three packages that you have, or "missing".
4. Find `requests` on [pypi.org](https://pypi.org/). What is its newest version, and which Python versions does it need?

## Challenge

5. Write `check_requirements({"pytest": "8.0"})`, which returns a list of problems: missing packages, or versions that are too old.

## Summary

Install with `python -m pip install`, or `%pip install` in a notebook. Make sure you're using the right Python.

## Further reading

- [Python Packaging User Guide: Installing packages](https://packaging.python.org/en/latest/tutorials/installing-packages/)

[Stage overview](../README.md) | [Next: Environments and requirements →](02-environments-and-requirements.md)

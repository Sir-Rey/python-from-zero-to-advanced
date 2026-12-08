# Lesson 9: Documentation and automation

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/09-documentation-and-ci.ipynb)

## Learning objectives

- Write a README and useful docstrings.
- Run tests automatically with GitHub Actions.

## Introduction

Your code works, is tested and is on GitHub. Two things are left: telling people how to use it, and making sure it stays correct.

## The idea in plain English

A **README** is the instruction leaflet in the box. **Continuous integration** (CI) is a tireless assistant who runs all your tests each time you push.

## Why it matters

Without a README, nobody uses your work. Without CI, tests get forgotten.

## The README

Answer five questions:

```markdown
# Bird Damage

Measure bird damage in sorghum from panicle photos.

## Install

    python -m pip install -r requirements.txt

## Use

    python analyse.py data/raw --output results/damage.csv

## Example result

| image | damage % |
|---|---|
| p01.jpg | 12.5 |

## License

MIT
```

1. What is it? 2. How do I install it? 3. How do I use it? 4. What will I get? 5. May I use it?

### Check that nothing is missing

```python
def missing_sections(readme, required=("Install", "Use", "License")):
    headings = [line.lstrip("# ").strip() for line in readme.splitlines() if line.startswith("#")]
    return [name for name in required if name not in headings]


print(missing_sections("# Bird Damage\n\n## Install\n\n## Use\n"))
```

Output:

```text
['License']
```

## Docstrings

```python
def damage_percent(missing: int, total: int) -> float:
    """Return the percentage of grain that is missing.

    Args:
        missing: The number of missing grains.
        total: The number of grains the panicle would have undamaged.

    Returns:
        The damage, from 0 to 100.

    Raises:
        ValueError: If total is not above 0.

    Examples:
        >>> damage_percent(30, 400)
        7.5
    """
    if total <= 0:
        raise ValueError("total must be above 0")
    return missing / total * 100


print(damage_percent.__doc__.splitlines()[0])
```

Output:

```text
Return the percentage of grain that is missing.
```

The first line is a short summary. A simple function needs only that. Use the longer form for functions that others will call.

### Examples that test themselves

```python continue
import doctest

finder = doctest.DocTestFinder()
runner = doctest.DocTestRunner()
for test in finder.find(damage_percent, "damage_percent", globs={"damage_percent": damage_percent}):
    runner.run(test)
print(runner.summarize(verbose=False).failed, "failures")
```

Output:

```text
0 failures
```

`doctest` runs the `>>>` lines and compares the results, so your examples can't go out of date. In a project, simply run `python -m pytest --doctest-modules`.

### An example that has gone wrong

```python
import doctest


def double(n):
    """Return twice n.

    >>> double(4)
    9
    """
    return n * 2


runner = doctest.DocTestRunner(verbose=False)
for test in doctest.DocTestFinder().find(double, "double", globs={"double": double}):
    results = runner.run(test, out=lambda text: None)
print(results.failed, "failure")
```

Output:

```text
1 failure
```

### Which functions have no docstring?

```python
import ast


def undocumented(source):
    """Return the names of functions without a docstring."""
    tree = ast.parse(source)
    functions = [node for node in ast.walk(tree) if isinstance(node, ast.FunctionDef)]
    return [function.name for function in functions if ast.get_docstring(function) is None]


code = '''
def mean(values):
    """Return the mean."""
    return sum(values) / len(values)


def mystery(x):
    return x * 3
'''
print(undocumented(code))
```

Output:

```text
['mystery']
```

`ast` turns Python code into a tree that a program can inspect. Yes, trees again!

## GitHub Actions

Save this file as `.github/workflows/tests.yml` and push it:

```yaml
name: Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, windows-latest]
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.13"
      - run: python -m pip install -r requirements.txt pytest ruff
      - run: ruff check .
      - run: python -m pytest
```

**Line by line**

- `on`: when to run. Here, at every push and pull request.
- `matrix`: run everything on both Linux and Windows.
- `uses`: ready-made steps. The first gets your code, and the second installs Python.
- `run`: commands, just like in your terminal.

The results appear under the **Actions** tab, with a green tick or a red cross beside each commit. YAML uses indentation, like Python, so be careful with spaces.

**This course does the same.** Its [workflow file](https://github.com/Sir-Rey/python-from-zero-to-advanced/blob/main/.github/workflows/check.yml) runs the code examples you're reading, on both systems, at every change.

### What CI does, in miniature

```python
def run_checks(checks):
    """Run each check and stop at the first failure."""
    for name, check in checks:
        passed = check()
        print("PASS" if passed else "FAIL", name)
        if not passed:
            return False
    return True


checks = [
    ("formatting", lambda: True),
    ("tests", lambda: 1 + 1 == 3),
    ("deploy", lambda: True),
]
print("All good:", run_checks(checks))
```

Output:

```text
PASS formatting
FAIL tests
All good: False
```

The deployment never ran, because the tests failed. **CD**, continuous deployment, means publishing automatically once all the checks pass.

## Releases and changelogs

When a version is ready, create a **Release** on GitHub, with a tag such as `v0.1.0`. Keep a `CHANGELOG.md` that tells users what changed. For research, [Zenodo](https://zenodo.org/) can give a GitHub release a DOI, so that others can cite your code.

```python
def next_version(current, change):
    """Return the next version number."""
    major, minor, patch = (int(part) for part in current.split("."))
    if change == "major":
        return f"{major + 1}.0.0"
    if change == "minor":
        return f"{major}.{minor + 1}.0"
    return f"{major}.{minor}.{patch + 1}"


print(next_version("0.4.2", "patch"), next_version("0.4.2", "minor"), next_version("0.4.2", "major"))
```

Output:

```text
0.4.3 0.5.0 1.0.0
```

## Common mistakes

- **A README that's out of date.** Follow your own instructions on another computer now and then.
- **Ignoring a red cross.** If failures are normal, CI is useless. Fix it, or fix the test.
- **Secrets in workflow files.** Use **Settings > Secrets and variables** on GitHub.

> **Coming from R?** Docstrings do the job of roxygen2 comments, and `usethis::use_github_action()` sets up the same kind of CI.

## Practical applications

A thesis repository that an examiner can install, run and trust.

## Exercises

**Level 1**

1. Which five questions should a README answer?
2. When does the workflow above run?

**Level 2**

3. Write a full docstring with an example for a function of your own, and check it with `doctest`.
4. Write a README for one of your projects. Ask a friend to follow it without your help.

## Challenge

5. Add a GitHub Actions workflow to one of your repositories. Break a test on purpose and watch it fail. Then fix it.

## Summary

Write a README for users and docstrings for callers. Let GitHub Actions run your tests at every push.

## Further reading

- [GitHub Actions: Building and testing Python](https://docs.github.com/en/actions/use-cases-and-examples/building-and-testing/building-and-testing-python)
- [doctest](https://docs.python.org/3/library/doctest.html)

[← Previous](08-git-workflows.md) | [Stage overview](../README.md) | [Next: Stage 10 assessment →](../assessment.md)

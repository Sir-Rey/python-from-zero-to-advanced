# Lesson 8 (optional): Python environments

## Learning objectives

- Understand Python version numbers.
- Explain what an environment is.
- Create an environment for this course and use it in VS Code.

## Introduction

The early stages install nothing extra, so you can skip this lesson for now. Once you install packages, you need a way to stop one project's packages from breaking another's. That is what environments are for. Colab users don't need them, because each Colab session is already separate.

## The idea in plain English

**Version numbers.** In `3.13.2`, the `3` is the major version, `13` the feature version and `2` the bug-fix release. This course is written for **3.13**. Any recent 3.13 release will do, and later bug-fix releases are better.

**Environments.** An environment is a separate folder with its own Python and its own packages. Think of separate greenhouses: what you spray in one does not affect the others.

## Why it matters

Project A may need an old version of a package while project B needs a new one. With one shared installation, fixing B breaks A. If you already have an environment for real research, leave it alone and create a new one here.

## Option A: Anaconda (choose this if you already have it)

Open **Anaconda Prompt** from the Windows Start menu. On macOS or Linux, open Terminal. Type each line and press Enter:

```console
conda create --name python-course python=3.13
conda activate python-course
python --version
```

**Line by line**

1. Creates an environment named `python-course` containing Python 3.13. Type `y` when asked.
2. Steps inside that environment. The start of your prompt changes from `(base)` to `(python-course)`.
3. Asks Python for its version. You should see `Python 3.13.` followed by another number.

If you work in the prompt, run `conda activate python-course` **each time** you open it.

## Option B: Python from python.org

1. Go to [python.org/downloads](https://www.python.org/downloads/) and install Python 3.13.
2. Open **Command Prompt** and go to your course folder ([Lesson 7](07-the-terminal.md) shows how).
3. On Windows, run:

```console
py -3.13 -m venv .venv
.venv\Scripts\activate
python --version
```

On macOS or Linux:

```console
python3.13 -m venv .venv
source .venv/bin/activate
python --version
```

`venv` is Python's built-in environment tool. The first line creates an environment in a folder called `.venv`, and the second activates it.

## Use it in VS Code

Press `Ctrl+Shift+P`, type **Python: Select Interpreter** and choose `python-course` (or `.venv`). The ▷ button now uses that environment, with no need to activate it yourself.

## Common mistakes

| What you see | Likely cause | Fix |
|---|---|---|
| `'conda' is not recognized` | You are in the ordinary Command Prompt | Open Anaconda Prompt |
| `'python' is not recognized` | No environment is active, or Python isn't installed | Activate the environment |
| PowerShell says running scripts is disabled | PowerShell's script policy | Use Command Prompt instead |
| The wrong version number | A different Python is active | Activate `python-course` and check again |

## Practical applications

Researchers record the environment used for each paper, so that others can rerun the analysis with the same versions.

> **Coming from R?** The closest match is the `renv` package, which gives each project its own library.

## Exercises

**Level 1**

1. In `3.13.2`, which number is the feature version?
2. Run `conda env list` (Option A). Which environment has the `*`, and what do you think it means?

**Level 2**

3. Close the window, open a new one, and get back into your course environment. Write down the exact steps.

## Challenge

4. Create a second environment called `scratch`, check its Python version, then delete it. Find the delete command with `conda env remove --help`. Check the name carefully before you press Enter.

## Summary

Use one environment per project, and select it in VS Code.

## Further reading

- [conda: Managing environments](https://docs.conda.io/projects/conda/en/latest/user-guide/tasks/manage-environments.html)
- [Python: venv](https://docs.python.org/3/library/venv.html)

[← Previous](07-the-terminal.md) | [Stage overview](../README.md)

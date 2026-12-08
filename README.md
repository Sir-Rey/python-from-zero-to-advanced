# Python: From Zero to Advanced

[![Check lessons](https://github.com/Sir-Rey/python-from-zero-to-advanced/actions/workflows/check.yml/badge.svg)](https://github.com/Sir-Rey/python-from-zero-to-advanced/actions/workflows/check.yml)
![Runs in Colab and VS Code](https://img.shields.io/badge/runs%20in-Colab%20%7C%20VS%20Code-orange)
![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A free, step-by-step Python course that starts with "what is a program?" and ends with data analysis, machine learning and a U-Net that you build yourself. Many examples come from agriculture and biology.

**New here? [Start with Stage 00 →](00-getting-started/README.md)**

> **Complete:** 127 lessons in 15 stages, and 17 projects. Corrections and suggestions are welcome.

## Contents

- [Who it is for](#who-it-is-for)
- [Objectives](#objectives)
- [Learning roadmap](#learning-roadmap)
- [Set up](#set-up)
- [How to use the course](#how-to-use-the-course)
- [Repository structure](#repository-structure)
- [Resources](#resources)
- [Contributing and license](#contributing-and-license)

## Who it is for

- People who have never programmed.
- R users moving to Python. Look for the **Coming from R?** notes.
- Students and researchers heading towards data analysis, bioinformatics or computer vision.

**Prerequisites:** a computer and basic file skills. No programming or advanced mathematics.

## Objectives

- Teach understanding before memorisation.
- Explain every idea before using it.
- Give practice in every lesson, at three levels of difficulty.
- Keep every code example tested.

## Learning roadmap

Follow the stages in order. Each one relies on those before it.

| Stage | Topic | Status |
|---|---|---|
| 00 | [Getting started](00-getting-started/README.md) | ✅ Available |
| 01 | [Python fundamentals](01-python-fundamentals/README.md) | ✅ Available |
| 02 | [Control flow](02-control-flow/README.md) | ✅ Available |
| 03 | [Data structures](03-data-structures/README.md) | ✅ Available |
| 04 | [Functions and modules](04-functions/README.md), then the [beginner projects](15-capstone-projects/README.md) | ✅ Available |
| 05 | [Files and data](05-file-handling/README.md) | ✅ Available |
| 06 | [Error handling and debugging](06-error-handling/README.md) | ✅ Available |
| 07 | [Object-oriented programming](07-object-oriented-programming/README.md), then the [intermediate projects](15-capstone-projects/README.md) | ✅ Available |
| 08 | [Advanced Python](08-advanced-python/README.md) | ✅ Available |
| 09 | [Algorithms and data structures](09-algorithms-and-data-structures/README.md) | ✅ Available |
| 10 | [Development tools and testing](10-development-tools/README.md) | ✅ Available |
| 11 | [Scientific and data libraries](11-python-libraries/README.md) | ✅ Available |
| 12 | [Data analysis](12-data-analysis/README.md) | ✅ Available |
| 13 | [APIs, databases and automation](13-apis-databases-and-automation/README.md) | ✅ Available |
| 14 | [Machine learning and computer vision](14-machine-learning-and-computer-vision/README.md), then the [advanced projects](15-capstone-projects/README.md) | ✅ Available |
| 15 | [Projects](15-capstone-projects/README.md) | ✅ Available |

## Set up

Everything runs in **Google Colab** or **VS Code**. Pick one:

| | Google Colab (quickest) | VS Code |
|---|---|---|
| 1 | Open a lesson | Install [VS Code](https://code.visualstudio.com/) and [Python](https://www.python.org/downloads/) (Anaconda's Python works too) |
| 2 | Click **Open in Colab** | Add Microsoft's **Python** and **Jupyter** extensions |
| 3 | **File > Save a copy in Drive** | Click **Code > Download ZIP** above, extract it and open the folder |
| 4 | Press `Shift+Enter` to run a cell | Open a file in [`notebooks`](notebooks/README.md), or a `.py` file, and run it |

Try it now: [![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/00-getting-started/04-running-python.ipynb)

[Stage 00, Lesson 3](00-getting-started/lessons/03-setup-colab-and-vs-code.md) explains every step. Stages 00 to 09 need no extra packages. Stage 10 shows you how to install them, and [`requirements.txt`](requirements.txt) lists those for Stages 11 to 14. Stage 14 also uses PyTorch ([`requirements-ml.txt`](requirements-ml.txt)). Colab already has nearly all of them.

## How to use the course

1. **Open a lesson** in Colab or VS Code. Run each example, then change it and run it again.
2. **Do the exercises** at the end of the lesson:

   | Level | What it asks |
   |---|---|
   | Level 1 | Predict, identify, fix |
   | Level 2 | Write short programs |
   | Challenge (Level 3) | Solve a problem on your own |

3. **Check the [solutions](solutions/)** after a real attempt. Answers are folded away so you don't see them by accident.
4. **Finish each stage** with its assessment and mini-project.
5. **Build the [projects](15-capstone-projects/README.md)** as they open up.
6. **Track your progress.** Fork the repository and tick off lessons in the [progress tracker](progress/progress-tracker.md).

<details>
<summary><b>How fast should I go?</b></summary>

Three to five sessions of 45 minutes a week works for many people. If you can't do the Level 2 exercises, repeat the lesson before moving on.

</details>

## Repository structure

```text
00-getting-started/        One folder per stage:
├── README.md                overview and lesson list
├── lessons/                 explanations and exercises (.md)
├── examples/                programs to run (.py), from Stage 01
└── assessment.md            review questions and mini-project
15-capstone-projects/      Project briefs, by level
datasets/                  Simulated practice data
notebooks/                 The lessons and projects as notebooks, for Colab and VS Code
solutions/                 Explained answers, by stage
progress/                  Progress tracker
resources/                 R guide, glossary, cheat sheet, links
tools/                     Scripts that test the lessons and make the notebooks
```

## Resources

- [R to Python guide](resources/r-to-python.md)
- [Glossary](resources/glossary.md)
- [Cheat sheet](resources/cheat-sheet.md)
- [Further learning](resources/further-learning.md)
- [Publishing and maintaining a repository](resources/maintaining-the-course.md)

## Contributing and license

Corrections and suggestions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Changes are listed in the [changelog](CHANGELOG.md).

Released under the [MIT License](LICENSE). The course was written with the help of Claude, an AI assistant.

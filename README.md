# Python: From Zero to Advanced

[![Check lessons](https://github.com/Sir-Rey/python-from-zero-to-advanced/actions/workflows/check.yml/badge.svg)](https://github.com/Sir-Rey/python-from-zero-to-advanced/actions/workflows/check.yml)
![Python 3.13](https://img.shields.io/badge/python-3.13-blue)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A free, step-by-step Python course that starts with "what is a program?" and is growing towards data analysis, machine learning and computer vision. Many examples come from agriculture and biology.

**New here? [Start with Stage 00 →](00-getting-started/README.md)**

> **Status:** Stages 00 to 02 are complete. The rest are planned and will be added in order.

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
| 03 | Data structures | Planned |
| 04 | Functions and modules, then beginner projects | Planned |
| 05 | Files and data | Planned |
| 06 | Error handling and debugging | Planned |
| 07 | Object-oriented programming, then intermediate projects | Planned |
| 08 | Advanced Python | Planned |
| 09 | Algorithms and data structures | Planned |
| 10 | Development tools and testing | Planned |
| 11 | Scientific and data libraries | Planned |
| 12 | Data analysis | Planned |
| 13 | APIs, databases and automation | Planned |
| 14 | Machine learning and computer vision | Planned |
| 15 | Capstone projects | Planned |

## Set up

[Stage 00](00-getting-started/lessons/03-installing-python.md) explains every step. In short, with Anaconda:

```console
conda create --name python-course python=3.13
conda activate python-course
```

Then get the files. Either click **Code > Download ZIP** above, or use Git:

```console
git clone https://github.com/Sir-Rey/python-from-zero-to-advanced.git
cd python-from-zero-to-advanced
```

Run an example:

```console
python 01-python-fundamentals/examples/plot_report.py
```

The stages available now need no extra packages.

## How to use the course

1. **Read a lesson** and type the examples yourself.
2. **Do the exercises** at the end of the lesson:

   | Level | What it asks |
   |---|---|
   | Level 1 | Predict, identify, fix |
   | Level 2 | Write short programs |
   | Challenge (Level 3) | Solve a problem on your own |

3. **Check the [solutions](solutions/)** after a real attempt. Answers are folded away so you don't see them by accident.
4. **Finish each stage** with its assessment and mini-project.
5. **Track your progress.** Fork the repository and tick off lessons in the [progress tracker](progress/progress-tracker.md).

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
solutions/                 Explained answers, one file per stage
progress/                  Progress tracker
resources/                 R guide, glossary, cheat sheet, links
tools/                     Script that tests the lessons
```

## Resources

- [R to Python guide](resources/r-to-python.md)
- [Glossary](resources/glossary.md)
- [Cheat sheet](resources/cheat-sheet.md)
- [Further learning](resources/further-learning.md)

## Contributing and license

Corrections and suggestions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and the [Code of Conduct](CODE_OF_CONDUCT.md). Changes are listed in the [changelog](CHANGELOG.md).

Released under the [MIT License](LICENSE). The course was written with the help of Claude, an AI assistant.

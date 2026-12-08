# Contributing

Thank you for helping. Reports from beginners are especially useful: if something confused you, the lesson needs work.

## Report a problem

Open an issue and say which lesson it is, what you expected and what happened.

## Suggest a change

1. Fork the repository and create a branch, such as `fix-loop-example`.
2. Make your change.
3. Install the tools with `python -m pip install -r requirements-dev.txt`. Update the notebooks with `python tools/make_notebooks.py`, then run the checks with `python tools/check_lessons.py`.
4. Open a pull request explaining the change.

## Lesson structure

Each lesson has: learning objectives, introduction, the idea in plain English, why it matters, syntax, simple examples explained line by line, common mistakes, practical applications, exercises (Levels 1 and 2), challenge (Level 3), summary and further reading. Closely related sections may be combined.

## Writing rules

- Explain a term before using it. Use only what earlier lessons have taught.
- Introduce one new idea per example.
- Give plenty of examples. From Stage 05 on, aim for at least eight runnable ones in each lesson.
- Use short sentences and plain words.
- Link to official documentation where you can, and check that each link works.
- Write original explanations. Don't copy from other tutorials.

## Code rules

- Everything must run in both Google Colab and VS Code.
- Target Python 3.13 and follow PEP 8.
- Use clear names with units, such as `height_cm`.
- Name folders and lessons with hyphens, and Python files with underscores.

## How code blocks are tested

`tools/check_lessons.py` runs the code blocks and checks internal links.

| Block starts with | What the checker does |
|---|---|
| ` ```python ` | Runs it. If a line starting with `Output` and a `text` block follow, the output must match |
| ` ```python error ` | Must fail, and the last line of the error must match |
| ` ```python continue ` | Runs it after the blocks it carries on from. Can be combined, as in `error continue` |
| ` ```python download ` | Doesn't run it, but makes it a notebook cell (for downloading practice data) |
| ` ```python exercise ` | Doesn't run it (unfinished or deliberately broken code) |

Blocks can read the files in `datasets/` by name.

For code that uses `input()`, put the typed values on the line above the block: `<!-- stdin: 5|2.5 -->`.

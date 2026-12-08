"""Turn the lessons and projects into notebooks for Colab and VS Code.

Usage: python tools/make_notebooks.py          (write the notebooks)
       python tools/make_notebooks.py --check  (fail if any are out of date)
"""

import json
import posixpath
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REPO = "Sir-Rey/python-from-zero-to-advanced"
BADGE_START = "[![Open in Colab]"

CODE = re.compile(
    r"(?:^<!-- stdin: .*? -->\n)?^```python([^\n]*)\n(.*?)^```\n",
    re.DOTALL | re.MULTILINE,
)
LINK = re.compile(r"\]\((?!https?://|#)([^)\s]+)\)")


def notebook_path(lesson):
    stage = lesson.parent.parent.name
    return ROOT / "notebooks" / stage / f"{lesson.stem}.ipynb"


def badge(lesson):
    target = notebook_path(lesson).relative_to(ROOT).as_posix()
    return (
        f"{BADGE_START}(https://colab.research.google.com/assets/colab-badge.svg)]"
        f"(https://colab.research.google.com/github/{REPO}/blob/main/{target})"
    )


def add_badge(lesson, text):
    """Put the Colab button under the lesson title."""
    title, _, rest = text.partition("\n")
    lines = rest.lstrip("\n").split("\n")
    if lines[0].startswith(BADGE_START):
        rest = "\n".join(lines[1:])
    return f"{title}\n\n{badge(lesson)}\n\n{rest.lstrip()}"


def make_notebook(lesson, text):
    cells = []

    def add(kind, source, may_fail=False):
        source = source.strip("\n")
        if not source.strip():
            return
        cell = {
            "cell_type": kind,
            "id": f"cell-{len(cells)}",
            "metadata": {"tags": ["raises-exception"]} if may_fail else {},
            "source": source.splitlines(keepends=True),
        }
        if kind == "code":
            cell.update(execution_count=None, outputs=[])
        cells.append(cell)

    folder = lesson.parent.relative_to(ROOT).as_posix()

    def full_link(match):
        path = posixpath.normpath(posixpath.join(folder, match[1]))
        return f"](https://github.com/{REPO}/blob/main/{path})"

    def add_text(source):
        # Leave an empty cell for answers after Level 2 and after the challenge.
        for part in re.split(
            r"^(?=## (?:Challenge|Summary)$)", source, flags=re.MULTILINE
        ):
            if part.startswith(("## Challenge", "## Summary")):
                add("code", "# Your answer here")
            add("markdown", LINK.sub(full_link, part))

    text = text.replace(badge(lesson) + "\n\n", "")
    # Project pages have no exercises section, so all their code becomes cells.
    exercises_start = text.find("## Exercises")
    position = 0
    for match in CODE.finditer(text):
        labels = set(match[1].split())
        # Broken examples outside the exercises are for reading only.
        if "exercise" in labels and match.start() < exercises_start:
            continue
        add_text(text[position : match.start()])
        add("code", match[2], may_fail=bool(labels & {"error", "exercise"}))
        position = match.end()
    add_text(text[position:])

    notebook = {
        "cells": cells,
        "metadata": {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3",
            },
            "language_info": {"name": "python"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
    return json.dumps(notebook, indent=1, ensure_ascii=False) + "\n"


def main():
    check = "--check" in sys.argv
    outdated = []
    wanted = set()

    def save(path, content):
        current = path.read_text(encoding="utf-8") if path.exists() else None
        if current == content:
            return
        outdated.append(path.relative_to(ROOT).as_posix())
        if not check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8", newline="\n")

    lessons = list(ROOT.glob("[0-9][0-9]-*/lessons/*.md"))
    projects = list(ROOT.glob("15-capstone-projects/*/*.md"))
    for lesson in sorted(lessons + projects):
        text = lesson.read_text(encoding="utf-8")
        if not CODE.search(text):
            continue
        text = add_badge(lesson, text)
        save(lesson, text)
        wanted.add(notebook_path(lesson))
        save(notebook_path(lesson), make_notebook(lesson, text))

    for path in ROOT.glob("notebooks/*/*.ipynb"):
        if path not in wanted:
            outdated.append(path.relative_to(ROOT).as_posix())
            if not check:
                path.unlink()

    print(f"{len(wanted)} notebooks, {len(outdated)} files changed or out of date")
    print("\n".join(outdated))
    return 1 if check and outdated else 0


if __name__ == "__main__":
    sys.exit(main())

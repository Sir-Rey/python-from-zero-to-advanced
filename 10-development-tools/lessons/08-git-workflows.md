# Lesson 8: Git workflows

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Sir-Rey/python-from-zero-to-advanced/blob/main/notebooks/10-development-tools/08-git-workflows.ipynb)

## Learning objectives

- Work on a branch and merge it.
- Write useful commit messages.
- Resolve a conflict and undo mistakes.

## Introduction

In Stage 00 you learned to save versions. Now you'll use Git the way teams do: trying ideas safely, and reviewing changes before they count.

## The idea in plain English

A **branch** is a parallel draft of your project. You can rewrite a whole chapter in the draft while the main copy stays safe. If you like it, you **merge** it. If not, throw it away.

```text
main      A --- B ----------- E
                 \           /
new-chart         C ------- D
```

## Why it matters

The main branch always works. Experiments, however wild, stay separate until they're ready.

## The workflow

1. **Update** your main branch.
2. **Create a branch** for one task.
3. **Commit** small steps.
4. **Push** the branch to GitHub.
5. Open a **pull request** and look through the changes.
6. **Merge**, then delete the branch.

### In VS Code

| Step | What to click |
|---|---|
| Update | **Sync Changes** in the Source Control panel |
| New branch | The branch name at the bottom left, then **Create new branch** |
| Commit | Stage with **+**, write a message, **Commit** |
| Push | **Publish Branch** |
| Pull request | GitHub shows a **Compare & pull request** button |
| Switch back | The branch name at the bottom left, then `main` |

### As commands

```console
git switch main
git pull
git switch --create add-yield-chart
git add analysis.py
git commit -m "Add yield chart by variety"
git push --set-upstream origin add-yield-chart
```

## Try it safely

This creates a practice repository in a temporary folder and runs real Git commands. It needs Git to be installed. Colab has it already.

```python
import subprocess
import tempfile
from pathlib import Path

folder = tempfile.TemporaryDirectory()
repo = Path(folder.name)


def git(*arguments):
    """Run a Git command in the practice repository."""
    identity = ["-c", "user.name=Student", "-c", "user.email=student@example.com"]
    settings = ["-c", "commit.gpgsign=false", "-c", "core.autocrlf=false"]
    command = ["git", *identity, *settings, *arguments]
    result = subprocess.run(command, cwd=repo, capture_output=True, text=True)
    return result.stdout.strip()


git("init", "--initial-branch=main")
(repo / "notes.txt").write_text("Plot 1 healthy\n", encoding="utf-8")
git("add", "notes.txt")
git("commit", "-m", "Add field notes")
print(git("log", "--format=%s"))
```

Output:

```text
Add field notes
```

### Make a branch

```python continue
git("switch", "--create", "add-plot-2")
(repo / "notes.txt").write_text("Plot 1 healthy\nPlot 2 has rust\n", encoding="utf-8")
git("commit", "--all", "-m", "Record rust in plot 2")
print(git("branch", "--show-current"))
print((repo / "notes.txt").read_text(encoding="utf-8"))
```

Output:

```text
add-plot-2
Plot 1 healthy
Plot 2 has rust
```

### The main branch hasn't changed

```python continue
git("switch", "main")
print((repo / "notes.txt").read_text(encoding="utf-8"))
```

Output:

```text
Plot 1 healthy
```

The file on your disk really changed when you switched.

### Merge

```python continue
git("merge", "add-plot-2")
print((repo / "notes.txt").read_text(encoding="utf-8"))
print(git("log", "--format=%s"))
```

Output:

```text
Plot 1 healthy
Plot 2 has rust

Record rust in plot 2
Add field notes
```

### See what changed

```python continue
difference = git("diff", "HEAD~1", "HEAD")
print([line for line in difference.splitlines() if line.startswith(("+P", "-P"))])
```

Output:

```text
['+Plot 2 has rust']
```

`HEAD` is the latest commit, and `HEAD~1` is the one before. `+` marks added lines, and `-` marks removed ones.

## A conflict

If two branches change the **same line**, Git can't choose for you:

```python continue
git("switch", "--create", "version-a")
(repo / "notes.txt").write_text("Plot 1 very healthy\nPlot 2 has rust\n", encoding="utf-8")
git("commit", "--all", "-m", "Say very healthy")

git("switch", "main")
(repo / "notes.txt").write_text("Plot 1 has aphids\nPlot 2 has rust\n", encoding="utf-8")
git("commit", "--all", "-m", "Record aphids")

git("merge", "version-a")
print((repo / "notes.txt").read_text(encoding="utf-8"))
```

Output:

```text
<<<<<<< HEAD
Plot 1 has aphids
=======
Plot 1 very healthy
>>>>>>> version-a
Plot 2 has rust
```

Between `<<<<<<<` and `=======` is your version. Below that is the other one. VS Code shows buttons such as **Accept Current Change** above them. To resolve a conflict, edit the file until it's right, remove the markers and commit:

```python continue
(repo / "notes.txt").write_text("Plot 1 has aphids\nPlot 2 has rust\n", encoding="utf-8")
git("commit", "--all", "-m", "Merge version-a, keeping aphids")
print(git("status", "--short") == "")
```

Output:

```text
True
```

### Undo a commit safely

```python continue
(repo / "notes.txt").write_text("oops\n", encoding="utf-8")
git("commit", "--all", "-m", "Break everything")
git("revert", "--no-edit", "HEAD")
print((repo / "notes.txt").read_text(encoding="utf-8"))
print(git("log", "-2", "--format=%s"))
```

Output:

```text
Plot 1 has aphids
Plot 2 has rust

Revert "Break everything"
Break everything
```

`revert` adds a new commit that undoes the old one. The history stays honest, so it's safe on shared branches.

### Clean up

```python continue
folder.cleanup()
print(repo.exists())
```

Output:

```text
False
```

## Good commit messages

Finish the sentence: "If applied, this commit will ..."

| Poor | Better |
|---|---|
| `stuff` | `Add yield chart by variety` |
| `fixed it` | `Fix mean when a plot is missing` |
| `changes and new things` | Two separate commits |

If the reason isn't obvious, leave a blank line and explain **why**.

### Check a message

```python
def message_problems(message):
    first_line = message.splitlines()[0] if message else ""
    problems = []
    if not 10 <= len(first_line) <= 72:
        problems.append("the first line should have 10 to 72 characters")
    if first_line.endswith("."):
        problems.append("no full stop at the end")
    if first_line[:1].islower():
        problems.append("start with a capital letter")
    return problems


print(message_problems("stuff."))
print(message_problems("Fix mean when a plot is missing"))
```

Output:

```text
['the first line should have 10 to 72 characters', 'no full stop at the end', 'start with a capital letter']
[]
```

## Fixing mistakes

| Problem | In VS Code or the terminal |
|---|---|
| Undo changes to a file you haven't committed | **Discard Changes** (they can't be recovered) |
| Undo a commit that is already on GitHub | `git revert <commit>` |
| Committed to the wrong branch, not pushed yet | Ask for help before trying `reset` |

> Avoid `git push --force` and `git reset --hard` until you know exactly what they do. They can destroy work.

## Common mistakes

- **One giant commit a week.** Commit each time something small works.
- **Long-lived branches.** The longer you wait, the more conflicts you get.
- **Committing data, results or secrets.** Check the list of files before each commit.

## Practical applications

Trying a new analysis method without risking the version that your supervisor has approved.

## Exercises

**Level 1**

1. Why work on a branch?
2. Improve this message: `update`.

**Level 2**

3. In a repository of your own, make a branch, change the README, and merge it through a pull request on GitHub.
4. Create a conflict on purpose, as above, and resolve it in VS Code.

## Challenge

5. Find a small mistake or an unclear sentence in this course. Fork the repository, fix it on a branch, and open a pull request.

## Summary

Use a branch for each task, with small commits and clear messages. Review changes in a pull request, then merge. Undo with `revert`.

## Further reading

- [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
- [Learn Git Branching](https://learngitbranching.js.org/) (interactive)

[← Previous](07-logging-and-configuration.md) | [Stage overview](../README.md) | [Next: Documentation and automation →](09-documentation-and-ci.md)
